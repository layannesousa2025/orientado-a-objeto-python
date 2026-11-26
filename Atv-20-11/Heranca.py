# Classe Animal
class Animal:
    def __init__(self, nome): #metódo construtor
        self.nome = nome      # atributo de instância

    def comer(self): # metódo
        print(f"{self.nome} está se alimentando.") # printa o nome do animal e a ação de se alimentar

class Cachorro(Animal): # herança da classe Animal
    def latir(self): # metódo
        print(f"{self.nome} está latindo.") # printa o nome do cachorro e a ação de latir


class Gato(Animal): # herança da classe Animal
    def miar(self): # metódo
        print(f"{self.nome} está miando.") # printa o nome do gato e a ação de miar


cachorro = Cachorro("Rex") # Cria uma instância da classe Cachorro
gato = Gato("Whiskers")    # Cria uma instância da classe Gato


cachorro.comer()  # Saída: Rex está se alimentando.
cachorro.latir()
    
gato.comer()  # Saída: Whiskers está se alimentando.
gato.miar()   # Saída: Whiskers está miando.