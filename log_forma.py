import customtkinter as ctk

class LogForma(ctk.CTkFrame):
    def __init__(self, master, on_login_success):
        super().__init__(master)
        self.master = master
        self.on_login_success = on_login_success
        self.create_widges()

    def create_widges(self):
        self.title_label = ctk.CTkLabel(
            self,
            text = "Вход в систему",
            font = ("Times New Roman", 20, "bold")
        )
        self.title_label.pack(pady=20)

        self.login_entry = ctk.CTkEntry(
            self,
            placeholder_text = "Логин",
            width=250
        )
        self.login_entry.pack(pady = 10)

        self.password_entry = ctk.CTkEntry(
            self,
            placeholder_text = "Пароль",
            show = "*",
            width=250,
        )
        self.password_entry.pack(pady = 10)

        self.login_btn = ctk.CTkButton(
            self,
            text = "Войти",
            command = self.login,
            fg_color = "#00FA9A",
            text_color = "black"
        )
        self.login_btn.pack(pady = 10)

        self.guest_btn = ctk.CTkButton(
            self,
            text = "Войти как гость",
            command = self.guest,
            fg_color = "#7FFF00"
        )
        self.guest_btn.pack(pady = 10)

    def login(self):
        user = self.login_entry.get()
        password = self.password_entry.get()

        self.on_login_success(user, password)

    def guest(self):
        self.on_login_success("guest", "")