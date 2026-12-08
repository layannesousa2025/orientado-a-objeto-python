# Classe Pessoa
# Crie uma classe Pessoa com os seguintes atributos:
# nome
# idade

# Requisitos:
# Utilize encapsulamento para proteger o atributo idade.
# Crie um método para consultar a idade.
# Crie um método para alterar a idade.
# Não permita que a idade seja menor que zero.
print("-------------")
print("Atividade 01-12!")
print("-------------")


class Pessoa:
    print("verificando a idade da pessoa!")
  
    def __init__(self, nome, idade):
        self.nome = nome
        self.__idade = idade if idade >= 0 else 0

    # Método para consultar a idade
    def consultar_idade(self):
        return self.__idade

    # Método para alterar a idade
    def alterar_idade(self, nova_idade):
        if nova_idade >= 0:
            self.__idade = nova_idade
            print("Idade alterada com sucesso!")
        else:
            print("Erro: a idade não pode ser menor que zero.")


# Criando um objeto
pessoa1 = Pessoa("Layanne", 22)

# Consultando a idade
print("Idade:", pessoa1.consultar_idade())

# Alterando a idade
pessoa1.alterar_idade(35)

# Consultando novamente
print("Nova idade:", pessoa1.consultar_idade())


       
      