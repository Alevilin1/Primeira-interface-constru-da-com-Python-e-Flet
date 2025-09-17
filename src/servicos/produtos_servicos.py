from modelos.produto import Produto
from modelos.ProdutosLoja import ProdutosLoja

xboxProduto = Produto(nome="Xbox Series X", preco=4999, imagem="https://cdn.awsli.com.br/1258/1258259/produto/324562178/xbox-serie-x-galaxy-black-1vpk3h2o1t.png", avaliacao=2, marca="Microsoft", descricao="Apresentamos o xbox series x, nosso console mais rápido e poderoso de todos os tempos; jogue milhares de títulos de quatro gerações de consoles- todos os jogos têm melhor aparência e são melhor executados no xbox series x; no coração do series x está a xbox velocity architecture, que combina um ssd personalizado e software integrado para diminuir significativamente os tempos de carregamento dentro e fora do jogo.")
ps5Produto = Produto(nome="Playstation 5", preco=3950, imagem="https://droper-media.us-southeast-1.linodeobjects.com/222024134447964.webp", avaliacao=3, marca="Sony", descricao="Mergulhe em jogos com sons e visuais incríveis, incluindo títulos exclusivos para console do PlayStation Studios e retrocompatibilidade total para a sua biblioteca do PS4.")
ps5ProProduto = Produto(nome="Playstation 5 Pro", preco=6500, avaliacao=4, marca="Sony", descricao="Com o console PlayStation®5 Pro, os maiores criadores de jogos do mundo podem aprimorar seus jogos com recursos incríveis, como ray tracing avançado, definição de imagem super nítida para sua TV 4K e jogabilidade com alta taxa de quadros.", imagem="https://gadgetshieldz.com/cdn/shop/files/playstation-5-ps5-pro-skins-thumbnail.webp?v=1741325620")
xboxSeriesS = Produto(nome="Xbox Series S", preco=2500, imagem="https://rentoza.co.za/cdn/shop/files/MICROSOFTXBOXSERIESS.webp?v=1720601868", avaliacao=5, marca="Microsoft", descricao="Xbox series s, nosso xbox menor e mais elegante de todos os tempos; com taxas de quadros mais altas, tempos de carregamento mais rápidos e mundos mais ricos e dinâmicos, o xbox series s oferece desempenho e velocidade de última geração em um formato compacto e totalmente digital.")

produtosEstoque = ProdutosLoja()

produtosEstoque.adicionando_produto(ps5ProProduto)
produtosEstoque.adicionando_produto(xboxProduto)
produtosEstoque.adicionando_produto(xboxSeriesS)
produtosEstoque.adicionando_produto(ps5Produto)