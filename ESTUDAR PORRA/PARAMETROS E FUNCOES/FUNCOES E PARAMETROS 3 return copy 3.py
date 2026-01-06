def funcao1(x):
    x = 10
    print(f"funcao1 - x = {x}")



def funcao2(x):
    x = 20
    print(f"funcao1 - x = {x}")




x = 0

print(f"programa principal - x = {x}")
funcao1(x)
print(f"programa principal - x = {x}")
funcao2(x)
print(f"programa principal - x = {x}")

#nesse caso os dois nao tem return, dessa forma nao sao atribuidos a VN como solicitado, so saem no print da propria funçao