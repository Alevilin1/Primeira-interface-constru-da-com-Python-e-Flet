from modelos.produto import ProdutoCarrinho
from modelos.produto import Produto

class CarrinhoLoja:
    def __init__(self):
        self.carinhoLoja = []
        pass

    def adicionando_produto(self, produto, quantidade):

        self.jaExiste = False

        for i in range(len(self.carinhoLoja)):
                if self.carinhoLoja[i].produto.nome == produto.nome:
                    self.jaExiste = True
                    
                if self.jaExiste:
                     self.carinhoLoja[i].quantidade = self.carinhoLoja[i].quantidade + quantidade
                     break
                     

        if self.jaExiste == False:
            novoProduto = ProdutoCarrinho(produto, quantidade)
            self.carinhoLoja.append(novoProduto)
        else:
             print("Produto já existente!")

        self.mostrando_carrinho()


    def excluir_produto(self, index):
        self.carinhoLoja.pop(index)


    def removendo_quantidade(self, index):
        produtoCar = self.carinhoLoja[index] 

        if produtoCar.quantidade > 1:
            novoProduto = ProdutoCarrinho(produto=Produto(produtoCar.produto.nome, produtoCar.produto.preco, produtoCar.produto.imagem, produtoCar.produto.avaliacao), quantidade=produtoCar.quantidade - 1)
            self.carinhoLoja[index] = novoProduto

        self.mostrando_carrinho()
        
    def aumentando_quantidade(self, index):
        produtoCar = self.carinhoLoja[index]
        novoProduto = ProdutoCarrinho(produto=Produto(produtoCar.produto.nome, produtoCar.produto.preco, produtoCar.produto.imagem, produtoCar.produto.avaliacao), quantidade=produtoCar.quantidade + 1)
        self.carinhoLoja[index] = novoProduto

        #print(self.carinhoLoja[index].quantidade)

        self.mostrando_carrinho()
                
    def mostrando_carrinho(self):
        for i in self.carinhoLoja:
            print(f"{i.produto.nome} {i.produto.preco} {i.quantidade}")

    def calcular_total(self):
        total = 0
        for i in self.carinhoLoja:
            total += i.produto.preco * i.quantidade

        return total

