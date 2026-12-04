# Instrumentos musicais
# Crie uma classe Instrumento com o método tocar().
# Crie as classes filhas:
# Violao
# Piano
# Bateria
# Cada classe deve implementar seu próprio comportamento para o método
# tocar().
# Depois, crie uma lista de instrumentos e percorra todos eles chamando o
# método tocar().
print("-------------")
print("sistema de instrumentos musicais!")
print("-------------")

class Instrumento:
    print("\n tocando instrumentos musicais: \n")
    def tocar(self):
        pass

class Violao(Instrumento):
    def tocar(self):
        return "Tocando violão"

class Piano(Instrumento):
    def tocar(self):
        return "Tocando piano"

class Bateria(Instrumento):
    def tocar(self):
        return "Tocando bateria"

# Criando uma lista de instrumentos
instrumentos = [Violao(), Piano(), Bateria()]

# Percorrendo todos os instrumentos e chamando o método tocar()
for instrumento in instrumentos:
    print(instrumento.tocar())