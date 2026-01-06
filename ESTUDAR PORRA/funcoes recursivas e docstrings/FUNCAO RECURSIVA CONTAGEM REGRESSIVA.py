def regressiva(x):
    print(x)
    if x > 0:
        regressiva(x - 1)#ela chama a sim mesmo durante a funçao
    else:
        print("Acabou")


regressiva(10)



print("\n")

#mesma coisa usando for
for y in range(10, -1, -1):#ate -1 para ir ate 0, e o ultimo digito e como eu quero
    print(y)
print("Acabou")
