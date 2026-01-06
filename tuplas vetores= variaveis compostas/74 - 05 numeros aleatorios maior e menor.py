from random import randint


aleatorio = (randint(1, 5), randint(1, 5), randint(1, 5), randint(1, 5), randint(1, 5))# Computador ira gera 05 numeros aleatorios entre 01 e 10
print("Os valores sorteados foram:")
for n in aleatorio:#assim para cada numero gerado no aleatorio ele ira printar o valor
    print(f"{n} ", end=" ")

print(f"\nO maior valor sorteado foi {max(aleatorio)}")
print(f"O menor valor sorteado foi {min(aleatorio)}")