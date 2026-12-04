# Sistema de animais

# Crie uma classe Animal com os atributos:
# nome
# idade

# Crie as seguintes classes filhas:
# Cachorro
# Gato
# Calopsita

# Cada classe deve possuir um método chamado emitir_som().
# Implemente o método em cada classe filha para apresentar um som diferente.


class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

class Cachorro(Animal):
    def emitir_som(self):
        print("Au Au!")

class Gato(Animal):
    def emitir_som(self):
        print("Miau!")

class Calopsita(Animal):
    def emitir_som(self):
        print("Piu Piu!")

# Criando objetos das classes filhas
cachorro1 = Cachorro("Rex", 3)
gato1 = Gato("Mimi", 2)
calopsita1 = Calopsita("Loro", 1)

cachorro1.emitir_som()
gato1.emitir_som()
calopsita1.emitir_som()