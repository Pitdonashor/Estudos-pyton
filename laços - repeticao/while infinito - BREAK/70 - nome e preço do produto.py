total = 0
custo1000 = 0
preçobarado = 0
produtobarato = ' '
c = 'S'
while c == 'S':
    produto = input("Qual o nome do produto ?:\n ")
    preço = float(input("Qual o preço:\n "))
    

    total += preço

    if preço > 1000:
        custo1000 += 1

    if custo1000 == 1:
        preçobarado = preço
        produtobarato = produto
    else:
        if preçobarado > preço:
            preçobarado = preço
            produtobarato = produto
    
    c = input("quer continuar ? S / N \n").upper()

print(f"{total:.2f} Foi o total gasto")
print(f"{custo1000} Produtos custam mais de 1000")
print(f"{produto} Foi o produto mais barato")