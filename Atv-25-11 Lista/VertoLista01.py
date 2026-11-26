vetor = [4, 7, 2, 7, 9, 7, 1]
x = int(input("Digite o número que deseja localizar: "))

indices = []
for indice, numero in enumerate(vetor):
    if numero == x:
        indices.append(indice)

print("Vetor original:", vetor)
print("Índices:", indices)