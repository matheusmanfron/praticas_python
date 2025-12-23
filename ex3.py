def calculadora(numero1, numero2, operacao):
    if operacao == "soma":
        resultado_soma = numero1 + numero2
        return f"Resultado da soma: {resultado_soma}"
    
    elif operacao == "subtração" or operacao == "subtracao":
        resultado_subtracao = numero1 - numero2
        return f"Resultado da subtração: {resultado_subtracao}"
    
    elif operacao == "multiplicação" or operacao == "multiplicacao":
        resultado_multiplicacao = numero1 * numero2
        return f"Resultado da multiplicação: {resultado_multiplicacao}"
    
    elif operacao == "divisão" or operacao == "divisao":
        if numero1 == 0 or numero2 == 0:
            return "Impossivel realizar divisao por 0"
        else:
            resultado_divisao = numero1 / numero2
            return f"Resultado da divisão: {resultado_divisao}"
        
    else:
        return "Operação inexistente no sistema"
    
numero1 = int(input("Digite o primeiro número:"))
numero2 = int(input("Digite o segundo número:"))
operacao = str(input("Digite o tipo de operação (soma/subtração/multiplicação/divisão):"))

resultado_opercao = calculadora(numero1, numero2, operacao)
print(resultado_opercao)