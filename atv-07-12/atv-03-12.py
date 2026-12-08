# Controle de Estoque:

# Crie uma classe Produto com os atributos:
# Nome
# Preco
# Quantidade

# Requisitos:
# Utilize encapsulamento nos atributos preço e quantidade.
# Não permita preços negativos.
# Não permita quantidades negativas.
# Crie métodos para adicionar e remover unidades do estoque.
# Crie um método para exibir os dados do produto.

class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.__preco = preco if preco >= 0 else 0
        self.__quantidade = quantidade if quantidade >= 0 else 0

    # Método para adicionar unidades ao estoque
    def adicionar_estoque(self, quantidade):
        if quantidade > 0:
            self.__quantidade += quantidade
            print(f"{quantidade} unidades adicionadas ao estoque.")
        else:
            print("Quantidade inválida para adicionar ao estoque.")

    # Método para remover unidades do estoque
    def remover_estoque(self, quantidade):
        if 0 < quantidade <= self.__quantidade:
            self.__quantidade -= quantidade
            print(f"{quantidade} unidades removidas do estoque.")
        else:
            print("Quantidade inválida ou insuficiente no estoque.")

    # Método para exibir os dados do produto
    def exibir_dados(self):
        return f"Produto: {self.nome}, Preço: R${self.__preco:.2f}, Quantidade em estoque: {self.__quantidade}"