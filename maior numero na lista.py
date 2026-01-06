
numeros = []

for n in range (0, 5):
    num = int(input("insira 5 numeros interiros: "))
    numeros.append(num)

maior = max(numeros)

menor = min(numeros)

print(numeros)
print(f"o maior numero é {maior}")
print(f"o menor numero é {menor}")

