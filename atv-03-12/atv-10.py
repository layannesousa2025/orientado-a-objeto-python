# Sistema de banco
# Desenvolva um sistema bancário utilizando herança e polimorfismo.

# Crie uma classe ContaBancaria com:
# titular
# saldo

# Crie as classes filhas:
# ContaCorrente
# ContaPoupanca

# Requisitos:
# A classe principal deve possuir os métodos depositar() e sacar().
# A classe ContaCorrente deve permitir saque com limite adicional de R$ 500.
# A classe ContaPoupanca deve possuir um método render_juros().
# Sobrescreva pelo menos um método nas classes filhas.
# Crie objetos das duas classes e teste as operações.



class ContaBancaria:
    print("-------------")
    print("Bem-vindo ao sistema bancário!")
    print("-------------")
    
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print("Depósito realizado:", valor, "Novo saldo:", self.saldo)

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print("Saque realizado:", valor, "Novo saldo:", self.saldo)
        else:
            print("Saldo insuficiente para saque.")

class ContaCorrente(ContaBancaria):
    def sacar(self, valor):
        limite = 500
        if valor <= self.saldo + limite:
            self.saldo -= valor
            print("Saque realizado:", valor, "Novo saldo:", self.saldo)
        else:
            print("Saldo insuficiente para saque, mesmo com limite.")


class ContaPoupanca(ContaBancaria):
    def render_juros(self, taxa):
        juros = self.saldo * taxa
        self.saldo += juros
        print("Juros aplicados:", juros, "Novo saldo:", self.saldo)
         
       

# Criando objetos das classes filhas
conta_corrente = ContaCorrente("João", 1000)
conta_poupanca = ContaPoupanca("Maria", 2000)

# Testando operações na Conta Corrente
conta_corrente.depositar(500)
conta_corrente.sacar(1200)  # Saque dentro do limite
conta_corrente.sacar(2000)  # Saque acima do limite
    
# Testando operações na Conta Poupança
conta_poupanca.depositar(1000)
conta_poupanca.render_juros(0.05)  # Renderiza 5% de juros