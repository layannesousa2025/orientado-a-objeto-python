# Sistema de Funcionários

# Crie uma classe abstrata Funcionario.
# Requisitos:
# A classe deverá possuir os atributos nome e matricula.
# Crie um método abstrato chamado calcular_salario().
# Crie uma classe FuncionarioCLT.
# Crie uma classe FuncionarioPJ.
# Cada classe deverá implementar seu próprio cálculo de salário.

from abc import ABC, abstractmethod


class Funcionario(ABC):
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    @abstractmethod
    def calcular_salario(self):
        pass


class FuncionarioCLT(Funcionario):
    def __init__(self, nome, matricula, salario_base):
        super().__init__(nome, matricula)
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base


class FuncionarioPJ(Funcionario):
    def __init__(self, nome, matricula, valor_hora, horas_trabalhadas):
        super().__init__(nome, matricula)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    def calcular_salario(self):
        return self.valor_hora * self.horas_trabalhadas

# Criando os objetos
funcionario_clt = FuncionarioCLT("Tiago", "12345", 3000)
funcionario_pj = FuncionarioPJ("Maria", "67890", 50, 160)

print("Salário CLT:", funcionario_clt.calcular_salario())
print("Salário PJ:", funcionario_pj.calcular_salario())
