def contar_vogais(palavra):
    vogais = "aeiou"
    contador = 0
    palavra_minuscula = palavra.lower()

    for letra in palavra_minuscula:
        if letra in vogais:
            contador += 1
    return contador

palavra = str(input("Digite uma palavra: "))
total_vogais = contar_vogais(palavra)

print(f"O número de vogais na palavra {palavra} é: {total_vogais}")