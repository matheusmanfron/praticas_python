import random

linhas = 5
colunas = 5
matriz = []
soma = 0
soma_secundaria = 0
condicao_secundaria = linhas - 1

for i in range(linhas):
    linha = []
    for j in range(colunas):
        valor = random.randint(1, 10)
        linha.append(valor)
        if i == j:
            soma += i + j
        elif i + j == condicao_secundaria:
            soma_secundaria += valor
    matriz.append(linha)

print(f"Matriz completa: {matriz}")
print(f"Soma diagonal principal: {soma}")
print(f"Soma diagonal secundaria: {soma_secundaria}")