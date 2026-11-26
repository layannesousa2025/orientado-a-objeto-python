def soma(laranja, maca): # declarando a função soma
    soma = laranja + maca  # calculando a soma de laranja e maca
    return soma # retornando a soma de laranja e maca


laranja = int(input("Digite o número de laranjas: ")) # coletando o número de laranjas do usuário
maca = int(input("Digite o número de maçãs: ")) # coletando o número de maçãs do usuário

print(f"A soma da laranja e da maçã é: {soma(laranja, maca)}!") # printando a soma de laranja e maca
