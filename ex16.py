numeros = [1, 2, 2, 3, 4, 4, 4, 5]

def contar_numeros():
    numero1 = 1         
    numero2 = 2
    numero3 = 3
    numero4 = 4
    numero5 = 5
    contador1 = 0
    contador2 = 0
    contador3 = 0
    contador4 = 0
    contador5 = 0

    for numero in numeros:
        if numero == numero1:
            contador1 += 1
        elif numero == numero2:
            contador2 += 1
        elif numero == numero3:
            contador3 += 1
        elif numero == numero4:
            contador4 += 1
        elif numero == numero5:
            contador5 += 1
    numerosTotais = {
        "1": contador1,
        "2": contador2,
        "3": contador3,
        "4": contador4,
        "5": contador5
    }
    print(numerosTotais)
    
contar_numeros()