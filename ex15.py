lista_numeros = []

def preencher_lista():
    for i in range(10):
        numero = int(input(f"Digite o {i + 1}° número: "))
        lista_numeros.append(numero)
    print(lista_numeros)

def maiorMenor_numero():
    maior_numero = max(lista_numeros)
    print(f"O maior número da lista é: {maior_numero}")
    menor_numero = min(lista_numeros)
    print(f"O menor número da lista é: {menor_numero}")

def media():
    soma = 0
    soma = sum(lista_numeros)
    media = soma / len(lista_numeros)
    print(f"A média da lista é: {media}")

preencher_lista()
maiorMenor_numero()
media()