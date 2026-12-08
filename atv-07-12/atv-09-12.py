# Sistema de Formas Geométricas:

# Crie uma classe abstrata FormaGeometrica.
# Requisitos:
# Crie um método abstrato calcular_area().
# Crie uma classe Quadrado.
# Crie uma classe Retangulo.

# Crie uma classe Circulo.
# Cada classe deverá calcular sua própria área.


from abc import ABC, abstractmethod
import math

# Classe abstrata
class FormaGeometrica(ABC):

    @abstractmethod
    def calcular_area(self):
        pass


# Classe Quadrado
class Quadrado(FormaGeometrica):

    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado * self.lado


# Classe Retangulo
class Retangulo(FormaGeometrica):

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


# Classe Circulo
class Circulo(FormaGeometrica):

    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return math.pi * (self.raio ** 2)


# Criando os objetos
quadrado = Quadrado(5)
retangulo = Retangulo(4, 6)
circulo = Circulo(3)

# Calculando as áreas
print("Área do Quadrado:", quadrado.calcular_area())
print("Área do Retângulo:", retangulo.calcular_area())
print("Área do Círculo:", round(circulo.calcular_area(), 2))
