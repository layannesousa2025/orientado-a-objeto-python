def menor_numero(lista):  # Encontra o menor número em uma lista
    menor = lista[0]

    for numero in lista:
        if numero < menor:
            menor = numero
              
    return menor


numeros = [5, 2, 8, 1, 9,-15]
print(menor_numero(numeros))  # Resultado: -15
