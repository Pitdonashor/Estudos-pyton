from random import randint

# Computador escolhe um número fixo
computador = randint(0, 10)


while True:
        numero = int(input("Digite o valor:\n "))
        PI = input("Par ou Impar P / I:\n").upper()

        resultado = computador + numero

        if PI == 'P':
            if resultado % 2 == 0:
                print(f"Voce jogou {numero} e o computaodor {computador}\nTotal {resultado}\nVOCE GANHOU!")
            elif resultado % 2 != 0:
                print(f"Voce jogou {numero} e o computaodor {computador}\nTotal {resultado}\nVOCE PERDEU!")


        if PI == 'I':
            if resultado % 2 == 0:
                print(f"Voce jogou {numero} e o computaodor {computador}\nTotal {resultado}\nVOCE PERDEU!")
            elif resultado % 2 != 0:
                print(f"Voce jogou {numero} e o computaodor {computador}\nTotal {resultado}\nVOCE GANHOU!")

        break