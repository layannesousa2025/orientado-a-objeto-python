def verificar_palindromo(palavra: str) -> str:
    if len(palavra) < 3:
        return "?"

    if palavra.lower() == palavra.lower()[::-1]:
        return "S"

    return "N"


if __name__ == "__main__":
    palavra = input("Digite uma palavra: ")
    print(verificar_palindromo(palavra))