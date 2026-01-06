numero = int(input("Insira o numero que deseja a TABOADA: "))
c = 0

if numero >= 0:

    while True:
        
        c += 1
        resultado = c * numero  
        print("{} x {} = {}".format(numero, c, resultado))

        
        if c == 10:
            break

else:print("Algarismo errado, Digite um numero POSITIVO")