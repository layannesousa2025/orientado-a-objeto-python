# Desenvovam um sistema básico que cadastre diferentes tipos de funcionários e calcule seus salários. utilizando os conceitos vistos


# Classe Funcionário
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def calcular_salario(self):
        return self.salario


# Funcionário Front-end
class DevFront(Funcionario):
    def __init__(self, nome, salario, bonus=0):
        super().__init__(nome, salario)
        self.bonus = bonus

    def calcular_salario(self):
        return self.salario + self.bonus


# Funcionário Back-end
class DevBack(Funcionario):
    def __init__(self, nome, salario, comissao=0):
        super().__init__(nome, salario)
        self.comissao = comissao

    def calcular_salario(self):
        return self.salario + self.comissao


# Criando uma lista de funcionários
funcionarios = [
    DevFront("Alice", 5000, 1000),
    DevBack("Bob", 3000, 500)
]


# Mostrando os salários
for funcionario in funcionarios:
  print(funcionario.nome, "- Salário: R$", funcionario.calcular_salario())
