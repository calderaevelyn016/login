import flet as ft

def main(page: ft.Page):
    page.title = "Login"
    page.window_width = 350
    page.window_height = 350
    
    def login(e):
        if user.value == "admin" and pwd.value == "123":
            page.add(ft.Text(" Bienvenido!", color="green"))
        else:
            pwd.value = ""
            page.add(ft.Text(" Error", color="red"))
        page.update()
    
    user = ft.TextField(label="Usuario")
    pwd = ft.TextField(label="Contraseña", password=True)
    
    page.add(
        ft.Column([
            ft.Text("Login", size=30),
            user,
            pwd,
            ft.ElevatedButton("Entrar", on_click=login)
        ])
    )

ft.app(target=main)