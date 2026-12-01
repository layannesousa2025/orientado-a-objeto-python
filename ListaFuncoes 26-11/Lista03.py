def areas_retangulos(retangulos):
    nova_lista = []

    for largura, altura in retangulos:
        area = largura * altura
        nova_lista.append(area)

    return nova_lista


# Exemplo de uso:
meus_retangulos = [(5, 3), (10, 2)]
print(areas_retangulos(meus_retangulos))  # Vai mostrar: [15, 20]