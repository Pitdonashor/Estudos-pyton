numero = int(input("Insira o numero que deseja a TABOADA: "))

for c in range(1, 11):
    resultado = c * numero  
    print("{} x {} = {}".format(numero, c, resultado))
