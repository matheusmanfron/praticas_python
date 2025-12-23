import random
def jogo_adivinhacao():
    print("JOGO ADIVINHE O NÚMERO!!!!!!!")

    numero_secreto = random.randint(1, 50)
    tentativas = 0
    limite_tentativas = 7
    acertou = False
    
    print("Adivinhe um número entre 1 e 50")
    print(f"Você tem {limite_tentativas} tentativas.")

    while tentativas < limite_tentativas and not acertou:
        tentativas += 1
        print(f"Tenteativa {tentativas} em {limite_tentativas}")

        chute_str = input("Digite seu palpite: ")
        chute = int(chute_str)

        if chute == numero_secreto:
            print(f"Parabens você acertou em {tentativas} tentativas")
            acertou = True
        elif chute > numero_secreto:
            print("Tente um número mais baixo")
        else:
            print("Tente um número mais alto")
    if not acertou:
        print("Que pena, suas tentativas acabaram")
        print(f"O número secreto é: {numero_secreto}")
    print("Fim de jogo")

jogo_adivinhacao()