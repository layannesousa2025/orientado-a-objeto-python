# Classe Veículo

# Crie uma classe Veiculo que represente um veículo de maneira genérica.
# Requisitos:
# Crie um método ligar().
# Crie um método desligar().
# Crie um método abstrato mover().
# Utilize o módulo abc do Python para implementar a abstração.
# Depois, crie  duas classes:
# Carro
# Moto
# Cada uma deverá implementar seu próprio método mover().
print("------------------")
print("Sistema de Veículos!!!")
print("------------------")



from abc import ABC, abstractmethod
# Classe abstrata
class Veiculo(ABC):

    def ligar(self):
        print("Veículo ligado!")

    def desligar(self):
        print("Veículo desligado!")

    @abstractmethod
    def mover(self):
        pass


# Classe Carro
class Carro(Veiculo):

    def mover(self):
        print("O carro está andando pelas ruas.")


# Classe Moto
class Moto(Veiculo):

    def mover(self):
        print("A moto está acelerando na estrada.")


# Criando os objetos
carro1 = Carro()
moto1 = Moto()

# Testando o carro
carro1.ligar()
carro1.mover()
carro1.desligar()

print("------------------")

# Testando a moto
moto1.ligar()
moto1.mover()
moto1.desligar()


     
