import flet as ft

def rota_home(page, info, pv):
        page.clean()
        page.route = "/"
        page.add(
        ft.Column([
            info,
            ft.Container(
                height=20,
            ),
            ft.Container(
                alignment=ft.alignment.center,
                content=ft.Text("PRODUTOS EM DESTAQUE", color=ft.Colors.WHITE, size=20, weight=ft.FontWeight.BOLD),
                padding=10
            ),
            pv
        ]))
        page.update()


