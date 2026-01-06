num1 = int(input("Digite um numero: "))
num2 = int(input("Digite um numero: "))
num3 = int(input("Digite um numero: "))
num4 = int(input("Digite um numero: "))

tupla = (num1, num2, num3, num4)

print(f"Voce digitou os valores {tupla}")

print(f"O valor 09 apareceu {tupla.count(9)} vezes")

if tupla[0] == 3:
    print("O valor 03 apareceu na 01° posição")
elif tupla[1] == 3:
    print("O valor 03 apareceu na 02° posição")
elif tupla[2] == 3:
    print("O valor 03 apareceu na 03° posição")
elif tupla[3] == 3:
    print("O valor 03 apareceu na 04° posição")
else:
    print("O valor 03 nao aparece em nenuma posição")

print("Os valores pares digitados foram", end=" ")

for n in tupla:
    if n % 2 == 0:
        print(f"{n}", end=" ")

