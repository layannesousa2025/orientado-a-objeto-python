# Sistema de Transporte
# Desenvolva um sistema para gerenciar diferentes tipos de transporte.
# Requisitos:
# Crie uma classe abstrata Transporte.
# Crie um método abstrato calcular_tarifa().
# Crie um método abstrato iniciar_viagem().
# Utilize encapsulamento para proteger a quantidade de passageiros.
# Crie as classes Onibus, Metro e Taxi.
# Cada transporte deverá calcular sua tarifa de maneira diferente.
print("--------")
print("Sistema de Transporte")
print("--------")
from abc import ABC, abstractmethod

# Classe abstrata Transporte
class Transporte(ABC):

    def __init__(self, passageiros):
        self.__passageiros = passageiros

    # Método para consultar passageiros
    def consultar_passageiros(self):
        return self.__passageiros

    @abstractmethod
    def calcular_tarifa(self):
        pass

    @abstractmethod
    def iniciar_viagem(self):
        pass


# Classe Onibus
class Onibus(Transporte):

    def calcular_tarifa(self):
        return self.consultar_passageiros() * 5

    def iniciar_viagem(self):
        return "Ônibus iniciou a viagem!"


# Classe Metro
class Metro(Transporte):

    def calcular_tarifa(self):
        return self.consultar_passageiros() * 4

    def iniciar_viagem(self):
        return "Metrô iniciou a viagem!"


# Classe Taxi
class Taxi(Transporte):

    def calcular_tarifa(self):
        return self.consultar_passageiros() * 10

    def iniciar_viagem(self):
        return "Táxi iniciou a viagem!"


# Criando os objetos
onibus = Onibus(10)
metro = Metro(10)
taxi = Taxi(2)

# Testando o ônibus
print(onibus.iniciar_viagem())
print("Passageiros:", onibus.consultar_passageiros())
print("Tarifa: R$", onibus.calcular_tarifa())

print("----------------------")

# Testando o metrô
print(metro.iniciar_viagem())
print("Passageiros:", metro.consultar_passageiros())
print("Tarifa: R$", metro.calcular_tarifa())

print("----------------------")

# Testando o táxi
print(taxi.iniciar_viagem())
print("Passageiros:", taxi.consultar_passageiros())
print("Tarifa: R$", taxi.calcular_tarifa())
