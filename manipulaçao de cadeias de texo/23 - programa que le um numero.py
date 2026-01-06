numero = input(("digite um numero ?"))

separado = " ".join(numero)
separado2 = separado.split()

print("Unidade", separado2[0])
print("Dezena", separado2[1])
print("Centena", separado2[2])
print("Milhar", separado2[3])