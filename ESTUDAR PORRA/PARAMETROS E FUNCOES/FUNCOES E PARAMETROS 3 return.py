def funcao1(x):
    x = 10
    print(f"funcao1 - x = {x}")

                    #nao tem o return, por isso quando chamar a funçao nao vai sair nada vai sair "none"

def funcao2(x):
    x = 20
    print(f"funcao1 - x = {x}")

    return x #com retur passou a ser global


vn = 0

print(f"programa principal - vn = {vn}")
vn = funcao1(vn) #aparece no print da funçao
print(f"programa principal - vn = {vn}")#porem por nao ter return, nao atribui o valor a vn
vn = funcao2(vn)
print(f"programa principal - x = {vn}")
