numeros = [2, 4, 5, 4, 7, 4, 2]

moda = numeros[0]

for numero in numeros:
    if numeros.count(numero) > numeros.count(moda):
        moda = numero

print("Moda:", moda)