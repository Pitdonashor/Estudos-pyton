n = int(input("digite um numero para calcular seu fatorial: "))
c = n
f = 1 #a variavel inical de multiplicação é 1
print("Calculando {}!\n".format(n), end=" ")
while c > 0:   
    print("{} ".format(c), end=" ")
    print(" x " if c > 1 else " = ", end=" ")# isso formata o sinal de X e = na impressao
    f = f * c
    c = c - 1

print("{}".format(f)) 
