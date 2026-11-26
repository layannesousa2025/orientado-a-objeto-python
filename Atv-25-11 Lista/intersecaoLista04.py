lista_a = [1, 2, 3, 4]
lista_b = [3, 4, 5, 6]

intersecao = []

for numero in lista_a:
    if numero in lista_b:
        intersecao.append(numero)

print("Interseção:", intersecao)