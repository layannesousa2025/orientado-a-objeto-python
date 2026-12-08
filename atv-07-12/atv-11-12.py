# Sistema de Biblioteca:
# Desenvolva um sistema de biblioteca utilizando POO.

# Crie uma classe Livro com:
# Título.
# Autor.
# Quantidade disponível.

# Requisitos:
# Utilize encapsulamento para proteger a quantidade disponível.
# Crie métodos para emprestar e devolver livros.
# Não permita emprestar livros indisponíveis.
# Crie também uma classe abstrata UsuarioBiblioteca, com um método abstrato
# consultar_limite_emprestimos().
# Implemente duas classes:
# Aluno
# Professor
# Cada uma deverá possuir um limite diferente de empréstimos.



from abc import ABC, abstractmethod

# Classe Livro
class Livro:

    def __init__(self, titulo, autor, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.__quantidade = quantidade

    # Método para emprestar livro
    def emprestar(self):
        if self.__quantidade > 0:
            self.__quantidade -= 1
            print("Livro emprestado com sucesso!")
        else:
            print("Livro indisponível para empréstimo.")

    # Método para devolver livro
    def devolver(self):
        self.__quantidade += 1
        print("Livro devolvido com sucesso!")

    # Método para consultar quantidade
    def consultar_quantidade(self):
        return self.__quantidade


# Classe abstrata UsuarioBiblioteca
class UsuarioBiblioteca(ABC):

    @abstractmethod
    def consultar_limite_emprestimos(self):
        pass


# Classe Aluno
class Aluno(UsuarioBiblioteca):

    def consultar_limite_emprestimos(self):
        return 3


# Classe Professor
class Professor(UsuarioBiblioteca):

    def consultar_limite_emprestimos(self):
        return 5


# Criando um livro
livro1 = Livro("Dom Casmurro", "Machado de Assis", 2)

# Criando usuários
aluno1 = Aluno()
professor1 = Professor()

# Testando empréstimos
print("Quantidade disponível:", livro1.consultar_quantidade())

livro1.emprestar()
livro1.emprestar()
livro1.emprestar()

# Consultando quantidade após empréstimos
print("Quantidade disponível:", livro1.consultar_quantidade())

# Devolvendo livro
livro1.devolver()

print("Quantidade disponível:", livro1.consultar_quantidade())

# Consultando limites de empréstimos
print("Limite do aluno:", aluno1.consultar_limite_emprestimos())
print("Limite do professor:", professor1.consultar_limite_emprestimos())
