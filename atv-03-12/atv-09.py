# Sistema de escola
# Desenvolva um pequeno sistema escolar utilizando herança e polimorfismo.
# Crie uma classe principal chamada Pessoa, com:
# nome
# idade

# Crie as classes filhas:
# Aluno, com matrícula e nota.
# Professor, com disciplina e salário.
# Coordenador, com setor e salário.

# Requisitos:
# Todas as classes devem herdar de Pessoa.
# Utilize super() nos construtores.
# Todas as classes devem possuir um método apresentar().
# Cada classe deve apresentar uma mensagem diferente.

# Crie uma lista com objetos de todas as classes e percorra utilizando o método
# apresentar().


print("-------------")
print("Bem-vindo ao sistema escolar!!!")
print("-------------")


class Pessoa:
    print("\n apresentando estudantes,professores e coordenadores cadastrados: \n")

    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        pass


class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula, nota):
        super().__init__(nome, idade)
        self.matricula = matricula
        self.nota = nota

    def apresentar(self):
        return f"Aluno: {self.nome}, Idade: {self.idade}, Matrícula: {self.matricula}, Nota: {self.nota}"

class Professor(Pessoa):
    def __init__(self, nome, idade, disciplina, salario):
        super().__init__(nome, idade)
        self.disciplina = disciplina
        self.salario = salario

    def apresentar(self):
        return f"Professor: {self.nome}, Idade: {self.idade}, Disciplina: {self.disciplina}, Salário: {self.salario}"

class Coordenador(Pessoa):
    def __init__(self, nome, idade, setor, salario):
        super().__init__(nome, idade)
        self.setor = setor
        self.salario = salario

    def apresentar(self):
        return f"Coordenador: {self.nome}, Idade: {self.idade}, Setor: {self.setor}, Salário: {self.salario}"

# Criando uma lista com objetos de todas as classes
pessoas = [
    Aluno("João", 20, "12345", 8.5),
    Professor("Maria", 35, "Matemática", 3000),
    Coordenador("Carlos", 40, "Administração", 4000)
]

# Percorrendo a lista e chamando o método apresentar()
for pessoa in pessoas:
    print(pessoa.apresentar())  
