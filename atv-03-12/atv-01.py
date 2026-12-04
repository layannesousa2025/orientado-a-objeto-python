# Classes Pessoa e Aluno
# Crie uma classe Pessoa com os seguintes atributos:
# nome
# idade
#cpf

# Depois, crie uma classe Aluno que herde de Pessoa e adicione o atributo:
#- matricula

# Requisitos:
# Utilize o método __init__() nas duas classes.
# Utilize super() para chamar o construtor da classe mãe.
# Crie um método exibir_dados() para apresentar as informações do aluno.
# Crie um objeto da classe Aluno e teste o método.

print("----------")
print("Exercício 1 - Classes Pessoa e Aluno\n")
print("---------")

class Pessoa:
    print("Meu cadastro fictício \n")

    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf


class Aluno(Pessoa):
    def __init__(self, nome, idade, cpf, matricula):
        super().__init__(nome, idade, cpf)
        self.matricula = matricula

    def exibir_dados(self):
        print("Nome:", self.nome)
        print("Idade:", self.idade)
        print("CPF: ***.***.***-**")
        print("Matrícula:", self.matricula)


aluno1 = Aluno("Lay", 22, "123.456.789-00", "2023001")

aluno1.exibir_dados()
