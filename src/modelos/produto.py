class Produto:
    def __init__(self, nome, preco, imagem, avaliacao, marca="Nenhuma", descricao="Vazio"):
        self.nome = nome
        self.preco = preco
        self.imagem = imagem
        self.avaliacao = avaliacao
        self.marca = marca
        self.descricao = descricao
        pass

class ProdutoCarrinho:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade
        pass