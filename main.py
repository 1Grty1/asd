import flet as ft

def main(page: ft.Page):
    page.add(ft.Text("Привет, Android!"))

if __name__ == "__main__":
    ft.app(target=main)
