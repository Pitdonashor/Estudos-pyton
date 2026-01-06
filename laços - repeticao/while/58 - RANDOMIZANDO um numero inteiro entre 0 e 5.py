from random import randint

# Computador escolhe um número fixo
computador = randint(0, 5)

acertou = False
tentativas = 0

while not acertou:
    numero = int(input("Digite um numero entre 0 e 5: "))
    tentativas += 1
    
    if numero == computador:
        acertou = True
        print("Parabéns! Você acertou! O número era {}".format(computador))
        print("Você precisou de {} tentativa(s)".format(tentativas))
    else:
        print("{} Você errou! Tente novamente.".format(computador))