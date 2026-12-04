# Funcionários de uma empresa

# Crie uma classe Funcionario com:
# nome
# salário

# Depois, crie duas classes filhas:
# Gerente, que possui o atributo bonus.
# Desenvolvedor, que possui o atributo linguagem_programacao.

# Requisitos:
# Utilize herança.
# Utilize super() nos construtores.

# Crie um método para exibir os dados de cada funcionário.
# Crie pelo menos um objeto de cada classe.

print("-------------")
print("Bem-vindo ao sistema de funcionários!")
print("-------------")


class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def exibir_dados(self):
        print("Nome: " + self.nome + "\n" +
              "Salário: R$" + str(self.salario))

class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def exibir_dados(self):
        super().exibir_dados()
        print("Bônus: R$" + str(self.bonus))

class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario, linguagem_programacao):
        super().__init__(nome, salario)
        self.linguagem_programacao = linguagem_programacao

    def exibir_dados(self):
        super().exibir_dados()
        print("Linguagem de Programação: " + self.linguagem_programacao)

# Criando objetos das classes Gerente e Desenvolvedor
gerente1 = Gerente("Carlos Souza", 8000, 1500)
desenvolvedor1 = Desenvolvedor("Ana Lima", 5000, "Python")

# Exibindo os dados dos funcionários
print("Dados do Gerente:")
gerente1.exibir_dados()

print("\nDados do Desenvolvedor:")
desenvolvedor1.exibir_dados()