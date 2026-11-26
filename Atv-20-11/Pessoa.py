
#atributos de instância são variáveis que pertencem a um objeto específico e são definidas dentro do método __init__ da classe. Cada objeto criado a partir da classe terá seus próprios valores para esses atributos, permitindo que cada instância tenha características únicas.
class Pessoa:
    def __init__(self, nome, idade, peso, altura, corCabelo):  # Construtor
        self.nome = nome  # Atributo de instância
        self.idade = idade
        self.peso = peso
        self.altura = altura
        self.corCabelo = corCabelo
        

    def apresentar(self):  # Método
        print(
            f"Olá, meu nome é {self.nome}\n"
            f"Tenho {self.idade} anos.\n"
            f"Meu peso é {self.peso} kg.\n"
            f"Minha altura é {self.altura} m.\n"
            f"Minha cor de cabelo é {self.corCabelo}."
        )

# Criando o objeto
aluno = Pessoa("Layanne", 22, 60, 1.70, "Castanho")

# Acessando um método
aluno.apresentar()  # Saída: Olá, meu nome é Layanne e tenho 22 anos.
