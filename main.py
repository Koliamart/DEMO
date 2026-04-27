import customtkinter as ctk
from log_forma import LogForma
import mysql.connector

class App(ctk.CTk):
    def __init__(self, fg_color=None, **kvargs):
        super().__init__(fg_color, **kvargs)
        self.title("Магазин обуви")
        self.geometry('640x520')
        self.show_login_form()

    def show_login_form(self):
        self.login_form = LogForma(self, self.on_login_success)
        self.login_form.pack(expand=True, fill="both", padx = 20, pady = 20)

    def on_login_success(self, user, password):
        try:
            conn = mysql.connector.connect(
                host = 'localhost',
                user = user,
                password = password,
                database = 'mazaika'
            
            )
            print("Подключение к БД успешно")
            self.show_main_form()

        except mysql.connector.Error as error:
            print(f'Ошибка подключения: {error}')
        
    def show_main_form(self):
        print('Главная форма')


if __name__ == "__main__":
    app = App()
    app.mainloop()