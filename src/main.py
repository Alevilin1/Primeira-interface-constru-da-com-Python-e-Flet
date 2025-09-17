import flet as ft
from pages.pagina_carrinho import rota_carrinho
from utils import helpers
from servicos.produtos_servicos import produtosEstoque
from servicos.carrinho_servicos import carrinho
from pages.pagina_produto import rota_compra
from pages.pagina_home import rota_home




def main(page: ft.Page):
    page.bgcolor = '#111827'
    page.scroll = ft.ScrollMode.ADAPTIVE
    page.route = "/"
    page.padding = 0

    pv = ft.ListView(horizontal=True, height=350)
    #notificacao = ft.Container(content=ft.CircleAvatar(bgcolor=ft.Colors.RED, radius=5), alignment=ft.alignment.bottom_left)

    
    page.appbar = ft.AppBar(
        bgcolor='#111827',
        leading_width=100,
        leading=ft.Container( padding=ft.padding.only(left=20), content=ft.Row( 
            [ft.Icon(ft.Icons.HEXAGON_OUTLINED, color=ft.Colors.WHITE, size=24), ft.Text("LOJA", size=20, color=ft.Colors.WHITE)])),
            
            title=ft.Row(
            [
                ft.TextButton("Home", scale=.9, style=ft.ButtonStyle(color=ft.Colors.WHITE, overlay_color=ft.Colors.WHITE10), on_click=lambda e: rota_home(page, info, pv)),
                ft.TextButton("Shop", scale=.9, style=ft.ButtonStyle(color=ft.Colors.WHITE, overlay_color=ft.Colors.WHITE10),on_click=lambda e: print("Shop Clicado")),
                ft.TextButton("About", scale=.9, style=ft.ButtonStyle(color=ft.Colors.WHITE, overlay_color=ft.Colors.WHITE10), on_click=lambda e: print("About Clicado")),
                ft.TextButton("Contact",scale=.9, style=ft.ButtonStyle(color=ft.Colors.WHITE, overlay_color=ft.Colors.WHITE10), on_click=lambda e: print("Contact Clicado")),
            ]
        ),
        actions=[
                ft.IconButton(icon=ft.Icons.SHOPPING_CART_SHARP, on_click=lambda e: rota_carrinho(page)),
            ]
    )
    

    for i in produtosEstoque.produtos:
        cor = "#192633"
        item = ft.Card(
            margin=10,
            width=350,
            content=ft.Container(
                border_radius=ft.border_radius.all(10),
                bgcolor=cor,
                data={"cor_original": cor},
                on_hover=lambda e: helpers.on_hover_opacidade(e),            
                on_click=lambda e, p=i: rota_compra(page, p),
                content=ft.Stack([
                    ft.Container(
                        content=ft.Image(i.imagem, width=350, height=350),
                        alignment=ft.alignment.center
                    ),
                    ft.ListTile(
                        title=ft.Text(i.nome, color=ft.Colors.BLACK, weight=ft.FontWeight.BOLD),
                        subtitle=ft.Text(f"R$ {i.preco}", color=ft.Colors.BLACK, weight=ft.FontWeight.BOLD)
                    )
                ])
            )
        )

        pv.controls.append(item)


    info = ft.Row(
        [
        ft.Container(
            expand=True,
            height=600,
            #border_radius=10,
            padding=0,
            margin=0,
            #bgcolor='#3F3D42',
            content=ft.Stack([
                ft.Image(src="fundo.png", fit=ft.ImageFit.COVER, expand=True, opacity=0.6, height=2000, width=2000),
                ft.Column([
                    ft.Text("EXPLORE O FUTURO DA TECNOLOGIA", size=40, weight=ft.FontWeight.BOLD),
                    ft.Text("Venha conhecer a nossa loja", size=20)
                ], alignment="center", horizontal_alignment="center", expand=True)
            ], alignment=ft.alignment.center, expand=True),
            alignment=ft.alignment.center
        )
        ]
    )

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
        ])
        
        #lv     
    )

    page.update()

ft.app(main, assets_dir="src/assets")
