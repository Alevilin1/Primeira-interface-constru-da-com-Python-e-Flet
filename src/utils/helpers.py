import flet as ft
from servicos.carrinho_servicos import carrinho
import random


numAnterior = -1

def escolhendo_cor():
    global numAnterior
    listaCores = [
        '#F2D6AF',
        '#C4C4C4',
        '#22474A',
        "#1F4041",
        '#DEDFDF',
        "#264653",  
        "#2A9D8F", 
        "#E9C46A", 
        "#F4A261", 
        "#E76F51",  
        "#8D99AE",  
        "#6D597A",  
        "#355070", 
        
    ]

    #print(numAnterior)

    numTentativa = 0
    corEscolhida = random.randint(0, (len(listaCores) - 1))

    #print(corEscolhida)

    while (numAnterior == corEscolhida):

        numTentativa+=1

        if (numTentativa > 10):
            print("DESISTO")
            break # Parando o loop

        #print(f"{numTentativa} REPETIDA")
        corEscolhida = random.randint(0, (len(listaCores) - 1))



    numAnterior = corEscolhida
    return listaCores[corEscolhida]


def escurecendo_cor(hexa, fator):
    hexa = hexa.lstrip("#")


    r,g,b = (int(hexa[i:i+2], 16) for i in (0,2,4))

    #r = int(hexa[0:2], 16) # 16 serve para indicar que é um hexa e vai transformar para base 10
    #g = int(hexa[2:4], 16)
    #b = int(hexa[4:6], 16)

    r = int(r * fator)
    g = int(g * fator)
    b = int(b * fator)

    
    # Voltando o numero para hexa e retornando
    return f"#{r:02X}{g:02X}{b:02X}"

def on_hover(e):
    if e.data == "true":
        e.control.bgcolor = escurecendo_cor(e.control.data["cor_original"], 0.7)
    else:
        e.control.bgcolor = e.control.data["cor_original"]

    e.control.update()

def on_hover_opacidade(e):
    if e.data == "true":
        e.control.bgcolor = ft.Colors.with_opacity(0.7, e.control.data["cor_original"])
    else:
        e.control.bgcolor = e.control.data["cor_original"]

    e.control.update()

def cor_aleatoria():

    r,g,b = (random.randint(0,255)  for i in range(0,3))

    return f"#{r:02X}{g:02X}{b:02x}"


