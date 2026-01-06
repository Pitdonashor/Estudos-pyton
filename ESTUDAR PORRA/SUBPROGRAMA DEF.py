def diz_ola():           #esse comando define a função
    print ("alo mundo")  #linha de codigo a ser buscado pela funçao

#SUB PROGRAMA PODE SER CHAMADO VAIRAS VEZES

diz_ola()



escolha = input("Escolha uma opção de função: 1 ou 2\n")
if escolha == "1":
    def func1(x):#definiu a funçao como x
        return x + 1 #inseruiu 1 no valor de x
    s = func1(10)#acrescentou 10
 
else:
    def func2(x):
        return x + 2
    s = func2(10)
 
print(s)#printou o x = 1 + 10 ou x = 2 + 10