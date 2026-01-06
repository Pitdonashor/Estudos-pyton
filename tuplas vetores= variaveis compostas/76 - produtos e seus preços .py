listagem = ("Frango", 18.90, "Refrigerante", 9.99, "Pao", 10.00, "Queijo", 15.00)
print("-" * 30)
print("LISTAGEM DE PREÇOS")
print("-" * 30)
for pos in range (0, len(listagem)):
    if pos % 2 == 0:#aqui define a posiçao na tulpla, o frango esta na posiçao 0 entao e par, o 18.90 esta na 1 entao e impar
        print(f"{listagem[pos]:.<30}", end=" ")
    else:
        print(f"R${listagem[pos]:>7.2f}")
