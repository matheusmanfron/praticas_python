def fibonacci(numero):
    sequencia = []
    a, b = 0, 1
    while len(sequencia) < numero:
        soma = a + b
        sequencia.append(soma)
        a = b
        b = soma
    return sequencia

numero = 10

print(fibonacci(numero))