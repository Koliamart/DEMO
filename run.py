import customtkinter as ctk
import mysql.connector
from login_form import LoginForm

class App(ctk.CTk):
    def __init__(self, fg_color = None, **kwargs):
        super().__init__(fg_color, **kwargs)
        self.title('Магазин обуви')
        self.geometry('640x520')
        self.show_login_form()

    def show_login_form(self):
        self.login_form = LoginForm(self, self.on_login_success)
        self.login_form.pack(expand = True, fill = 'both', padx = 20, pady = 20)

    def on_login_success(self, user, password):
        try:
            conn = mysql.connector.connect(
                host = 'localhost',
                user = user,
                password = password,
                database = 'mazaika'
            )
            print('Подключение успешно')
            self.show_main_form()

        except mysql.connector.Error as error:
            print(f'Ошибка подключения: {error}')

    def show_main_form(self):
        print('Главная форма')


if __name__ == '__main__':
    app = App()
    app.mainloop()