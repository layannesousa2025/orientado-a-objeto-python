def quadrados_da_lista(numeros):
    nova_lista = []

    for numero in numeros:
        resultado = numero**2
        nova_lista.append(resultado)

    return nova_lista


# Exemplo de uso:
minha_lista = [2, 4, 5]
print(quadrados_da_lista(minha_lista))  # Vai mostrar: [4, 16, 25]