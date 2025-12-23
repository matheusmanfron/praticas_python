def verificarNumeroMaior(numero1, numero2):
    if numero1 > numero2:
        return f"{numero1} é maior que {numero2}"
    elif numero2 > numero1:
        return f"{numero2} é maior que {numero1}"
    else:
        return f"Números iguais"

numero1 = int(input("Digite o primeiro número:"))
numero2 = int(input("Digite o segundo número:"))

resultado = verificarNumeroMaior(numero1, numero2)
print(resultado)