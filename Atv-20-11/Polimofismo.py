# Classe Animal
class Animal:
    def __init__(self, nome): #metódo construtor
        self.nome = nome      # atributo de instância

    def emitir_som(self): # metódo
        print(f"{self.nome} está emitindo um som.") # printa o nome do animal e a ação de emitir som

class Cachorro(Animal): # herança da classe Animal
    def emitir_som(self): # metódo
        print("au aua au au!") # printa o nome do cachorro e a ação de latir


class Gato(Animal): # herança da classe Animal
    def emitir_som(self): # metódo
        print("miau miau miau!") # printa o nome do gato e a ação de miar

class Papagaio(Animal): # herança da classe Animal
    def emitir_som(self): # metódo
        print("pra pra pra!") # printa o nome do papagaio e a ação de falar

drDolittle = [
    Cachorro("Rex"),
    Gato("Mia"),
    Papagaio("Louro"),
]  # Cria uma lista de animais com diferentes tipos de som


for animal in drDolittle:
    animal.emitir_som()  # Saída: Cada animal emitirá seu som específico.
