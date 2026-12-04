# Sistema de transporte
# Crie uma classe Transporte com os atributos:
# capacidade
# velocidade_maxima

# Crie as classes filhas:
# Onibus
# Aviao
# Navio

# Cada classe deverá implementar o método iniciar_viagem() com
# comportamentos diferentes.
# Crie uma função chamada realizar_viagem() que receba um objeto de
# transporte e execute seu método.

print("-------------")
print("Bem-vindo ao sistema de transporte!")
print("-------------")

class Transporte:
    print("\n iniciando viagem: \n")


    def __init__(self, capacidade, velocidade_maxima):
        self.capacidade = capacidade
        self.velocidade_maxima = velocidade_maxima

    def iniciar_viagem(self):
        pass

class Onibus(Transporte):
    def iniciar_viagem(self):
        return f"Ônibus iniciando viagem com capacidade de {self.capacidade} passageiros e velocidade máxima de {self.velocidade_maxima} km/h."

class Aviao(Transporte):
    def iniciar_viagem(self):
        return f"Avião iniciando viagem com capacidade de {self.capacidade} passageiros e velocidade máxima de {self.velocidade_maxima} km/h."

class Navio(Transporte):
    def iniciar_viagem(self):
        return f"Navio iniciando viagem com capacidade de {self.capacidade} passageiros e velocidade máxima de {self.velocidade_maxima} km/h."

# Função para realizar a viagem
def realizar_viagem(transporte):
    print(transporte.iniciar_viagem())

# Criando objetos das classes filhas
onibus = Onibus(50, 80) 
aviao = Aviao(200, 900)
navio = Navio(300, 40)

# Realizando viagens
realizar_viagem(onibus) 
realizar_viagem(aviao)
realizar_viagem(navio)


