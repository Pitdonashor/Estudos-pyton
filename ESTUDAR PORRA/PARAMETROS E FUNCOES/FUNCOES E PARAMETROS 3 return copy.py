def funcao1(x):
    x = 10
    print(f"funcao1 - x = {x}")



def funcao2(x):
    x = 20
    print(f"funcao1 - x = {x}")




vn = 0

print(f"programa principal - vn = {vn}")
vn = funcao1(vn) 
print(f"programa principal - vn = {vn}")
vn = funcao2(vn)
print(f"programa principal - x = {vn}")

#nesse caso os dois nao tem return, dessa forma nao sao atribuidos a VN como solicitado, so saem no print da propria funçao