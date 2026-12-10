# declaracao da classe Carro
class Carro:
        def __init__(self, marca, modelo, ano): # metodo construtor
            self.marca = marca      # atributo de instância do metodo construtor
            self.modelo = modelo
            self.ano = ano
    
        def exibir_informacoes(self): # metodo
            return f"Marca: {self.marca} Modelo: {self.modelo}, Ano: {self.ano}" # printa as informações do carro