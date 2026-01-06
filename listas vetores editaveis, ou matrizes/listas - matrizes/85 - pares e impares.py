lista = []
pares = []
impares = []

for i in range(1, 8):
    numeros = int(input("Digite o {}º valor: ".format(i)))
    if numeros % 2 == 0:
        pares.append(numeros)
    else:
        impares.append(numeros)

print(f"Os valores pares digitados foram {sorted(pares)}")
print(f"Os valores imres digitados foram {sorted(impares)}")

