def verificar_primo(numero):
    if numero <= 1:
        return False
    if numero == 2:    #Tratamento de casos especiais
        return True
    
    if numero % 2 == 0: #Tratar numeros pares maiores que 2
        return False
    
    #Calcular o limite superior
    limite = int(numero ** 0.5)#calculando a raiz quadrada elevando a potencia 0.5
    #Usando int para obter a parte inteira

    #Testar divisores impares
    for i in range(3, limite + 1, 2):#O teste começa no 3 e vai pulando de 2 em dois
        if numero % i == 0:
            #se o resto da divisão de i for 0, não é primo(False)
            return False
        #Se o loop terminar, o número é primo
    return True

numero = int(input("Digite um número: "))
print(f"O número {numero} é primo?: {verificar_primo(numero)}")