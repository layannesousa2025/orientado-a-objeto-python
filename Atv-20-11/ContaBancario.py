# Classe ContaBancaria
class ContaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

# Métodos da classe
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print('Depósito realizado: R$', valor)
        else:
            print('Valor inválido.')

    def sacar(self, valor):
        if valor <= 0:
            print('Valor de saque inválido.')
        elif valor > self.saldo:
            print('Saldo insuficiente!')
        else:
            self.saldo -= valor
            print('Saque realizado: R$', valor)

    def ver_saldo(self):
        print('Titular:', self.titular)
        print('Saldo atual: R$', self.saldo)


# Exemplo de uso
minha_conta = ContaBancaria('Layanne', 100)

minha_conta.ver_saldo()
minha_conta.depositar(10)
minha_conta.sacar(5)
minha_conta.ver_saldo()

