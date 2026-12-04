# Sistema de funcionários
# Crie uma classe Funcionario com os atributos:
# nome
# salario
# Crie duas classes filhas:
# FuncionarioCLT
# FuncionarioPJ
# Cada classe deve implementar um método chamado calcular_pagamento().
# Regras:
# CLT: recebe o salário com desconto de 10%.
# PJ: recebe o salário integral acrescido de 15%.
# Crie objetos das duas classes e apresente o pagamento calculado.

print("-------------")
print("Bem-vindo ao sistema de funcionários!")
print("-------------")

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario


class FuncionarioCLT(Funcionario):
    def calcular_pagamento(self):
        return self.salario * 0.9  # Desconto de 10%


class FuncionarioPJ(Funcionario):
    def calcular_pagamento(self):
        return self.salario * 1.15  # Acréscimo de 15%

# Criando objetos das classes filhas
funcionario_clt = FuncionarioCLT("João", 3000)
funcionario_pj = FuncionarioPJ("Maria", 3000)

# Apresentando o pagamento calculado
print("Funcionário CLT:", funcionario_clt.nome, funcionario_clt.calcular_pagamento())

print("Funcionário PJ:", funcionario_pj.nome, funcionario_pj.calcular_pagamento())