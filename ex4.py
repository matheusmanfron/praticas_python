def tabuada(numero):
    for i in range(1, 11):
        resultado = numero * i
        print(f"{numero} X {i} = {resultado}")

numero = int(input("Digite um número inteiro qualquer: "))
tabuada(numero)      