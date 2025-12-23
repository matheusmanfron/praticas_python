def somar_digitos(numero):
    soma = 0

    while numero > 0:
        digito = numero % 10
        soma += digito
        numero = numero // 10
    return soma

numero = int(input("Digite um número:"))
resultado = somar_digitos(numero)
print(f"a soma dos digitos do {numero} é: {resultado}")