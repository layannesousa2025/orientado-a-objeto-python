# Conta Bancária

# Crie uma classe ContaBancaria com os seguintes atributos:
# Cliente
# Saldo

# Requisitos:
# O saldo deve ser privado.
# Crie um método depositar() para adicionar dinheiro.
# Crie um método saque() para retirar dinheiro.
# Obs:Não permita saques superiores ao saldo disponível.
# Crie um método consultar_saldo().


print("-------------")
print("Atividade 02-12!")
print("-------------")

class ContaBancaria:

    def __init__(self, cliente, saldo):
        self.cliente = cliente
        self.__saldo = saldo

    # Método para depositar dinheiro
    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print("Depósito realizado com sucesso!")
        else:
            print("Valor de depósito inválido.")

    # Método para sacar dinheiro
    def saque(self, valor):
        if valor > 0 and valor <= self.__saldo:
            self.__saldo -= valor
            print("Saque realizado com sucesso!")
        else:
            print("Saldo insuficiente ou valor inválido.")

    # Método para consultar o saldo
    def consultar_saldo(self):
        return self.__saldo


# Recebendo informações do usuário
cliente = input("Digite o nome do cliente: ")
saldo = float(input("Digite o saldo inicial: R$ "))

# Criando a conta bancária
conta1 = ContaBancaria(cliente, saldo)

print("\nCliente:", conta1.cliente)
print("Saldo inicial: R$", conta1.consultar_saldo())

# Realizando depósito
valor_deposito = float(input("\nDigite o valor do depósito: R$ "))
conta1.depositar(valor_deposito)

# Realizando saque
valor_saque = float(input("\nDigite o valor do saque: R$ "))
conta1.saque(valor_saque)

# Consultando saldo final
print("\n-------------")
print("RESUMO DA CONTA")
print("-------------")
print("Cliente:", conta1.cliente)
print("Saldo atual: R$", conta1.consultar_saldo())
