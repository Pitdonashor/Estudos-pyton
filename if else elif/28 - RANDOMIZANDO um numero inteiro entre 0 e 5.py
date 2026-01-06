from random import randint #ele ira randomizar um numero inteiro " int "
computador = randint(0, 5)#randomizar um numero entre 0 e 5

numero = int(input("Digite um numero entre 0 e 5\n"))

if numero > computador:
    print("Seu numero {}\nNumero do computador {}\nVOCE GANHOU".format(numero, computador))

if numero < computador:
    print("Seu numero {}\nNumero do computador {}\nPERDEU".format(numero, computador))
if numero == computador:
    print("Seu numero {}\nNumero do computador {}\nEMPATE".format(numero, computador))