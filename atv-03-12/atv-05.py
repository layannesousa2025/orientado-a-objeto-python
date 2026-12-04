# Formas geométricas
# Crie uma classe FormaGeometrica com um método calcular_area().

# Depois, crie as classes:
# Quadrado
# Retangulo
# Circulo

# Cada classe deve implementar seu próprio método calcular_area().
# Fórmulas:
# Quadrado: lado × lado.
# Retângulo: base × altura.
# Círculo: π × raio2.

# Desafio: crie uma lista contendo objetos das três classes e percorra essa lista
# chamando calcular_area() para cada objeto.



import math

class FormaGeometrica:
    def calcular_area(self):
        pass


class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado * self.lado


class Retangulo(FormaGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


class Circulo(FormaGeometrica):
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return math.pi * self.raio ** 2


formas = [Quadrado(4), Retangulo(5, 3), Circulo(2)]

for forma in formas:
    print(forma.calcular_area())
