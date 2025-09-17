import flet as ft
from babel.numbers import format_currency
from servicos.carrinho_servicos import carrinho
from servicos.favoritos_servicos import favoritos

def rota_compra(page, produto):
    page.clean()

    mostrandoValor = ft.Text("1", size=18)
    

    #valorEncontrado = False

    def incrementando(e):
        novoValor = int(mostrandoValor.value) + 1
        mostrandoValor.value = novoValor
        page.update()

    def decrementando(e):
        valorAtual = int(mostrandoValor.value)

        if (valorAtual > 1):
            mostrandoValor.value = valorAtual - 1
            page.update()
        else:
            print("Não posso alterar o valor")
    
    precoFormatado = format_currency(produto.preco, 'BRL', locale='pt_BR')

    rowEstrelas = ft.Row(
            controls=[ft.Icon(name=ft.Icons.STAR_BORDER_OUTLINED, color=ft.Colors.YELLOW) for i in range(5)],
        
    )

    for i in range(produto.avaliacao):
        rowEstrelas.controls[i] = ft.Icon(name=ft.Icons.STAR, color=ft.Colors.YELLOW)

        
    #page.vertical_alignment = ft.MainAxisAlignment.CENTER
    #page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.route = "/compras"
    page.add(
        ft.Container(
            expand=True,
            alignment=ft.alignment.center,
            #bgcolor=ft.Colors.RED,
            content=ft.Column(
                [
                    ft.Container(height=50),
                    ft.Row(
                [
                    ft.Card(
                        content=ft.Image(produto.imagem, width=450, height=500),
                        color=ft.Colors.WHITE
                    ),
                    ft.Container(
                        height=500,
                        #bgcolor=ft.Colors.RED,
                        content=ft.Column(
                        [
                            #ft.Container(expand=True),
                            ft.Text(produto.nome, size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                            ft.Text(f"Marca: {produto.marca}"),
                            rowEstrelas,
                            ft.Text(precoFormatado, size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                            ft.Container(
                                width=500,
                                #bgcolor=ft.Colors.RED,
                                content=ft.Text(produto.descricao, size=16, color=ft.Colors.GREY, weight=ft.FontWeight.BOLD ,no_wrap=True, overflow=ft.TextOverflow.ELLIPSIS, max_lines=10),
                                expand=True
                            ),
                            #ft.Container(expand=True),
                            ft.Row(
                                [
                                    ft.Container(
                                        width=130,
                                        content=ft.Row(
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            controls=[
                                                ft.IconButton(ft.Icons.REMOVE,  on_click= lambda e: decrementando(e)),
                                                mostrandoValor,
                                                ft.IconButton(ft.Icons.ADD,  on_click= lambda e: incrementando(e)),
                                            ],
                                        ),
                                        bgcolor="#233648",
                                        border_radius=ft.border_radius.all(8)
                                    ),
                                    ft.FloatingActionButton("Adicionar ao carrinho", width= 200, height=45, bgcolor=ft.Colors.BLUE, shape=ft.ContinuousRectangleBorder(radius=12), on_click= lambda e: carrinho.adicionando_produto(produto, int(mostrandoValor.value))),
                                ]
                            )
                        ],
                        )
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )
    )

      
    page.update()