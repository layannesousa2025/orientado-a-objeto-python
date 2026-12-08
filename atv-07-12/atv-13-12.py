# Sistema de Loja Virtual
# Desenvolva um sistema de loja virtual.

# Requisitos:
# Crie uma classe Produto com preço e estoque encapsulados.
# Crie métodos para adicionar e remover produtos do estoque.
# Crie uma classe abstrata MetodoPagamento.
# Crie um método abstrato pagar().
# Implemente as classes CartaoCredito, Pix e Boleto.
# Crie uma classe Compra que utilize os métodos de pagamento.


from abc import ABC, abstractmethod

# Classe Produto
class Produto:

    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.__preco = preco
        self.__estoque = estoque

    # Consultar preço
    def consultar_preco(self):
        return self.__preco

    # Consultar estoque
    def consultar_estoque(self):
        return self.__estoque

    # Adicionar produtos ao estoque
    def adicionar_estoque(self, quantidade):
        if quantidade > 0:
            self.__estoque += quantidade
            print("Produtos adicionados ao estoque!")
        else:
            print("Quantidade inválida.")

    # Remover produtos do estoque
    def remover_estoque(self, quantidade):
        if quantidade > 0 and quantidade <= self.__estoque:
            self.__estoque -= quantidade
            print("Produto removido do estoque!")
        else:
            print("Estoque insuficiente ou quantidade inválida.")


# Classe abstrata MetodoPagamento
class MetodoPagamento(ABC):

    @abstractmethod
    def pagar(self, valor):
        pass


# Classe CartaoCredito
class CartaoCredito(MetodoPagamento):

    def pagar(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado com Cartão de Crédito!"


# Classe Pix
class Pix(MetodoPagamento):

    def pagar(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado via PIX!"


# Classe Boleto
class Boleto(MetodoPagamento):

    def pagar(self, valor):
        return f"Boleto gerado no valor de R$ {valor:.2f}!"


# Classe Compra
class Compra:

    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    # Realizar compra
    def finalizar_compra(self, metodo_pagamento):

        if self.quantidade > 0 and self.quantidade <= self.produto.consultar_estoque():

            valor_total = self.produto.consultar_preco() * self.quantidade

            self.produto.remover_estoque(self.quantidade)

            print(metodo_pagamento.pagar(valor_total))

        else:
            print("Compra não realizada. Estoque insuficiente ou quantidade inválida.")


# Criando produtos
produto1 = Produto("Notebook", 3000, 10)

# Consultando produto
print("Produto:", produto1.nome)
print("Preço: R$", produto1.consultar_preco())
print("Estoque:", produto1.consultar_estoque())

print("----------------------------")

# Adicionando estoque
produto1.adicionar_estoque(5)

# Criando métodos de pagamento
cartao = CartaoCredito()
pix = Pix()
boleto = Boleto()

# Criando uma compra
compra1 = Compra(produto1, 2)

# Finalizando compra com PIX
compra1.finalizar_compra(pix)

print("----------------------------")

# Consultando estoque final
print("Estoque final:", produto1.consultar_estoque())



    