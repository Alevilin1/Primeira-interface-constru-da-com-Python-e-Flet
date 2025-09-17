import flet as ft
from babel.numbers import format_currency
from servicos.carrinho_servicos import carrinho

def rota_carrinho(page):
    page.route = "/carrinho"
    lv = ft.ListView(width=700, on_scroll=True)
    placeholder_card_total = ft.Container(width=350)


    def diminuindo_quantidade(index):
        carrinho.removendo_quantidade(index)
        construir_carrinho()
        atualizar_card()
        page.update()
    
    def aumentando_quantidade(index):
        carrinho.aumentando_quantidade(index)
        construir_carrinho()
        atualizar_card()
        page.update()


    def construir_carrinho():
        lv.controls.clear()
        for index, i in enumerate(carrinho.carinhoLoja):
            item = ft.Card(
                content=ft.Container(
                        padding=ft.padding.all(10),
                        alignment=ft.alignment.center,
                        expand=True,
                        content=ft.Row([
                            ft.Row([
                                ft.Card(
                                width= 200,
                                height=200,
                                scale=0.9,
                                content=ft.Image(i.produto.imagem, width=100, height=100),
                                margin=ft.margin.all(10),
                                color=ft.Colors.WHITE
                            ),
                            ft.Text(i.produto.nome, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=18),
                            ]),
                            ft.Row([
                            ft.IconButton(icon=ft.Icons.REMOVE, icon_color=ft.Colors.GREY, icon_size=16, on_click= lambda e, idx=index: diminuindo_quantidade(idx)),
                            ft.Text(i.quantidade, color=ft.Colors.WHITE, size=16, weight=ft.FontWeight.BOLD),
                            ft.IconButton(icon=ft.Icons.ADD, icon_color=ft.Colors.GREY, icon_size=16, on_click=lambda e, idx=index: aumentando_quantidade(idx)) 
                            ]),
                            ft.Row([
                                ft.Text(f"{format_currency((i.produto.preco * i.quantidade), 'BRL', locale='pt_BR')}", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), #{format_currency((i.produto.preco * i.quantidade), 'BRL', locale='pt_BR')}
                                ft.Container(width=10),
                            ])
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
                ),
                width=700, height=200,
                color="#192633"
            )
            lv.controls.append(item) 

    
        
    def criar_card():

        valor_total = carrinho.calcular_total()

        total_formatado = format_currency(valor_total, 'BRL', locale='pt_BR')

        subTotal = ft.Row([
        ft.Text(f"SubTotal", size=16, color=ft.Colors.GREY),
        ft.Text(total_formatado, size=16, color=ft.Colors.WHITE)
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        freteTotal = ft.Row([
        ft.Text(f"Frete", size=16, color=ft.Colors.GREY),
        ft.Text("Gratis", size=16, color=ft.Colors.WHITE)
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        compraTotal =  ft.Row([
        ft.Text(f"Total", weight=ft.FontWeight.BOLD, size=18, color=ft.Colors.WHITE),
        ft.Text(total_formatado, weight=ft.FontWeight.BOLD, size=18, color=ft.Colors.WHITE)
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        botaoCompra =  ft.Row([
        ft.Container(padding=ft.padding.only(bottom=10, top=10),expand=True, content=ft.FloatingActionButton("Comprar", expand=True,  height=45, icon=ft.Icons.LOCK_ROUNDED, foreground_color=ft.Colors.WHITE, bgcolor="#1173D4", shape=ft.ContinuousRectangleBorder(radius=10)))
        ])

        return ft.Card(
                    width=300,
                    color="#192633",
                    content=ft.Container(
                        margin=ft.margin.all(25),
                        content=ft.Column([
                        subTotal,
                        freteTotal,
                        ft.Divider(),
                        compraTotal,
                        botaoCompra                       
                        ], alignment=ft.MainAxisAlignment.CENTER
                    ) 
                ),                  
            )

    def atualizar_card():
        placeholder_card_total.content = criar_card()
    
    
    construir_carrinho()
    atualizar_card()

    page.clean()
    page.add(
            ft.Container(
                alignment=ft.alignment.top_center,
                expand=True,    
                content=
                ft.Column([
                    ft.Container(height=50),
                    ft.Text("SEU CARRINHO", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                    ft.Row([
                    lv,
                    placeholder_card_total
                ], alignment=ft.MainAxisAlignment.CENTER, vertical_alignment=ft.CrossAxisAlignment.START)
            
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
            )
    )

    page.update()