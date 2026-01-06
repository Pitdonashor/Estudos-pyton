def funcao1():
    global x #x atribuido como global
    x = 10
    print(f"funcao1 - x = {x}")



def funcao2():
    global x #x atribuido como global
    x = 20
    print(f"funcao1 - x = {x}")




x = 0

print(f"programa principal - x = {x}")
funcao1()
print(f"apos funcao1 - x = {x}")
funcao2()
print(f"apos funcao2 - x = {x}")

#nesse caso o x apos a função ser chamada se torna o valor da função 