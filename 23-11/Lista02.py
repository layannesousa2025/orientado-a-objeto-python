# Lista de números
numeros = []

# Adicionando números à lista
while True:
    numero = int(input("Digite um número (negativo para parar): ")) # colete a lista de números
    if numero < 0:  # if o número for negativo, saia do loop
        break       # saia do loop
    if numero > 0:  # if o número for positivo, adicione à lista
        numeros.append(numero)  # Adicionando o número à lista

x = int(input("Digite X: ")) # colete o valor de X
print(x in numeros)  # printando se X está na lista de números