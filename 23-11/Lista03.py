vingadores = [
    "Homem de Ferro",
    "Capitão América",
    "Thor",
    "Hulk",
    "Viúva Negra",
    "Gavião Arqueiro",
]
print("\nLista inicial dos Vingadores:")
print(vingadores)

# Adicionar o Homem-Aranha ao final da lista.
vingadores.append("Homem-Aranha")
posicao = vingadores.index("Thor") + 1

print(f"\nO Homem-Aranha foi incluído. Thor está na posição {posicao}.")

# Remover os dois heróis da lista.
vingadores.remove("Viúva Negra")
vingadores.remove("Homem de Ferro")

print("\nLista dos Vingadores após as remoções:")
print(vingadores)