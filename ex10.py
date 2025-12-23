def palindromo(palavra):
    palavra_reversa = palavra[::-1]
    if palavra_reversa == palavra:
        return True
    else:
        return False

palavra = str(input("Digite uma palavra para conferir se é palindromo:"))

if palindromo(palavra):
    print("É palindromo")
else:
    print("Não é palindromo")