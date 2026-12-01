def duplicar_lista(lista):
    nova_lista = []

    for item in lista:
        nova_lista.append(item)
        nova_lista.append(item)

    return nova_lista


# Exemplo de uso:
minha_lista = ["maçã", "banana", "uva"]
resultado = duplicar_lista(minha_lista)
print(resultado)
# Vai mostrar: ['maçã', 'maçã', 'banana', 'banana', 'uva', 'uva']