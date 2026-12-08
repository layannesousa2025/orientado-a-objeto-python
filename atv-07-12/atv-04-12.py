# Cadastro de Funcionários
# Crie uma classe Funcionario com:
# nome
# salario
# Requisitos:
# O salário deve ser protegido por encapsulamento.
# Crie um método para consultar o salário.
# Crie um método para aumentar o salário em determinada porcentagem.
# Não permita salários negativos.

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.__salario = salario if salario >= 0 else 0

    # Método para consultar o salário
    def consultar_salario(self):
        return self.__salario

    # Método para aumentar o salário em determinada porcentagem
    def aumentar_salario(self, porcentagem):
        if porcentagem > 0:
            aumento = self.__salario * (porcentagem / 100)
            self.__salario += aumento
            print(f"Salário aumentado em {porcentagem}%. Novo salário: R${self.__salario:.2f}")
        else:
            print("Porcentagem inválida para aumento de salário.")

# Criando um objeto Funcionario
funcionario1 = Funcionario("Layanne", 3000)
print(funcionario1.consultar_salario())

    