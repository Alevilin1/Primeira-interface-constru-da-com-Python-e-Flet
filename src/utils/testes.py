from modelos.favoritos import Favoritos
from modelos.produto import Produto


fav = Favoritos()

def testandoFuncao():
    fav.adicionando_removendo_favorito(Produto("Carro", 1200, "NULL", 0))