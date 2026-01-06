c = 1
pares = 0
impares = 0
while c != 0: #enquanto for diferente
    c = int(input("Digite um valor: "))
    if c != 0: #para o 0 nao entrar na contagem
        if c % 2 == 0:
            pares += 1
        else: impares += 1

print("foram {} numeros pares e {} numeros impares".format(pares, impares))
    
