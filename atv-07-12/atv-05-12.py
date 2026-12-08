# Sistema de Senhas

# Crie uma classe Usuario com:
# nome_usuario
# senha]

# Requisitos:
# A senha deve ser um atributo privado.
# Crie um método para alterar a senha.
# A nova senha deve possuir pelo menos 8 caracteres.
# Crie um método para verificar se uma senha informada está correta.
# Nunca exiba a senha diretamente. Obs: ele deve retornar um: “login ou senha
# errada, tente novamente.”



print("---------------------------")
print(" SISTEMA DE CADASTRO")
print("---------------------------")

class Usuario:

    def __init__(self, nome_usuario, senha):
        self.nome_usuario = nome_usuario
        self.__senha = senha if len(senha) >= 8 else None

    # Método para alterar a senha
    def alterar_senha(self, nova_senha):
        if len(nova_senha) >= 8:
            self.__senha = nova_senha
            print("Senha alterada com sucesso!")
        else:
            print("Erro: a nova senha deve possuir pelo menos 8 caracteres.")

    # Método para verificar a senha
    def verificar_senha(self, senha_informada):
        if senha_informada == self.__senha and self.__senha is not None:
            return True
        else:
            return "Login ou senha errada, tente novamente."


# Recebendo dados do usuário
nome = input("Digite seu nome de usuário: ")
senha = input("Crie uma senha (mínimo 8 caracteres): ")

# Criando o objeto
usuario1 = Usuario(nome, senha)

# Verificando se a senha foi cadastrada corretamente
if usuario1.verificar_senha(senha) == True:

    print("\nCadastro realizado com sucesso!")

    # Realizando login
    print("\n--------- LOGIN ---------")
    login = input("Digite sua senha para entrar: ")

    print("Resultado:", usuario1.verificar_senha(login))

    # Alterando senha
    opcao = input("\nDeseja alterar sua senha? (sim/não): ")

    if opcao.lower() == "sim":
        nova_senha = input("Digite sua nova senha: ")
        usuario1.alterar_senha(nova_senha)

else:
    print("\nSenha inválida! Crie uma senha com pelo menos 8 caracteres.")

