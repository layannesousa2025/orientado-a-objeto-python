# Sistema de veículos
# Crie uma classe Veiculo com os atributos:
# marca
# modelo
# ano

# Depois, crie três classes filhas:
# Carro, com o atributo quantidade de portas.
# Moto, com o atributo cilindradas.
# Caminhao, com o atributo capacidade de carga.

# Requisitos:
# Todas as classes devem herdar de Veiculo.
# Utilize super() para reaproveitar o construtor.
# Crie um método exibir_informacoes() na classe principal.
# Teste o método com objetos das três classes.

class Veiculo:
    print("-------------")
    print("Bem-vindo à AutoLux!")
    print("Aqui você encontra os melhores veículos do mercado!")
    print("-------------")

    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def exibir_informacoes(self):
        print("Marca: " + self.marca + "\n" +
              "Modelo: " + self.modelo + "\n" +
              "Ano: " + str(self.ano))

class Carro(Veiculo):
    def __init__(self, marca, modelo, ano, quantidade_portas):
        super().__init__(marca, modelo, ano)
        self.quantidade_portas = quantidade_portas

    def exibir_informacoes(self):
        super().exibir_informacoes()
        print("Quantidade de Portas: " + str(self.quantidade_portas))

class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, cilindradas):
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas

    def exibir_informacoes(self):
        super().exibir_informacoes()
        print("Cilindradas: " + str(self.cilindradas))

class Caminhao(Veiculo):
    def __init__(self, marca, modelo, ano, capacidade_carga):
        super().__init__(marca, modelo, ano)
        self.capacidade_carga = capacidade_carga

    def exibir_informacoes(self):
        super().exibir_informacoes()
        print("Capacidade de Carga: " + str(self.capacidade_carga) + " kg")


# Criando objetos das classes Carro, Moto e Caminhao
carro1 = Carro("Toyota", "Corolla", 2020, 4)
moto1 = Moto("Honda", "CB500", 2019, 500)
caminhao1 = Caminhao("Volvo", "FH", 2021, 20000)

carro1.exibir_informacoes()
print()
moto1.exibir_informacoes()
print()
caminhao1.exibir_informacoes()
