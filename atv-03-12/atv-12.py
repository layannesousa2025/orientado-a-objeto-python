# Sistema de produtos
# Crie uma classe Produto com:
# nome
# preço

# Crie as classes filhas:
# ProdutoFisico, com o atributo peso.
# ProdutoDigital, com o atributo tamanho_arquivo.
#Cada classe deverá implementar o método calcular_preco_final().

# Regras:
# Produto físico: acrescentar 10% de frete ao preço.
# Produto digital: acrescentar 5% de taxa ao preço.
# Crie uma lista com diferentes produtos e apresente o preço final de cada um.


print("-------------")
print("bem-vindo a nossa lojinha virtual!!!")
print("Estamos com uma promoção de 10% de desconto em produtos físicos e 5% de desconto em produtos digitais.")
print("-------------")

class Produto:

    print("\nProdutos disponíveis: \n")

    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def calcular_preco_final(self):
        pass


class ProdutoFisico(Produto):
    def __init__(self, nome, preco, peso):
        super().__init__(nome, preco)
        self.peso = peso

    def calcular_preco_final(self):
        return self.preco * 1.10  # Acrescenta 10% de frete

class ProdutoDigital(Produto):
    def __init__(self, nome, preco, tamanho_arquivo):
        super().__init__(nome, preco)
        self.tamanho_arquivo = tamanho_arquivo

    def calcular_preco_final(self):
        return self.preco * 1.05  # Acrescenta 5% de taxa


# Criando uma lista de produtos
produtos = [
    ProdutoFisico("Livrinho Turma da Mônica: Lendas Brasileiras: ", 12, 0.5),
    ProdutoFisico("Camiseta: ", 22, 0.2),
    ProdutoDigital("E-book: ", 20, 5),
    ProdutoDigital("Software: ", 100, 500)
]

# Apresentando o preço final de cada produto
for produto in produtos:
    print(produto.nome, f"{produto.calcular_preco_final():.2f}")
