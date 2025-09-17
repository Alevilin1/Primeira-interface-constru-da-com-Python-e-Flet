from modelos.produto import Produto

class Favoritos:
    def __init__(self):
        self.listaFavoritos = [Produto("Carro", 0, "", 0)]
        pass

    def adicionando_removendo_favorito(self, produto):
        for index, item in enumerate(self.listaFavoritos):
            if produto.nome == item.nome:
                self.listaFavoritos.pop(index)
            else:
                self.listaFavoritos.append(produto)
            
