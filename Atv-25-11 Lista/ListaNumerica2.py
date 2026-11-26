def menor_numero(lista):  # Encontra o menor número em uma lista
    menor = lista[0]
    posicao = 1

    while posicao < len(lista):
        numero = lista[posicao]
        if numero < menor:
            menor = numero
        posicao += 1

    return menor


numeros = [5, 2, 8, 1, 9,-15]
print(menor_numero(numeros))  # Resultado: -15
