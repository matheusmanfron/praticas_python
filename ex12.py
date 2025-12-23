def media_notas(nota):
    soma = 0
    notas = []
    while nota >= 0:
        notas.append(nota)
        nota = float(input("Digite a nota dos alunos(digite numeros negativos para encerrar o registro de notas):"))
    soma = sum(notas)
    media = soma / len(notas)
    return media

nota = float(input("Digite a nota dos alunos(digite numeros negativos para encerrar o registro de notas):"))

media_turma = media_notas(nota)

print(f"A média final da turma é de: {media_turma}")