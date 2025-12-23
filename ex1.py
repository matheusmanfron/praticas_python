def verificar_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False

numero = int(input("Digite um número inteiro qualquer:"))

if verificar_par(numero):
    print("É par")
else:
    print("É impar")