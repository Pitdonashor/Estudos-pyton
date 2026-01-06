pessoas = []

for i in range(4):
    nome = input("Nome {}: ".format(i+1))
    idade = int(input("Idade {}: ".format({i+1})))
    sexo = input("Sexo (M/F): ".format({i+1})).upper()
    
    pessoas.append([nome, idade, sexo])

# Exibindo como matriz SE QUISER EXIBIR A MATRIZ
#print("\nMatriz 4x3:")   
#for linha in pessoas:
#    print(linha)
# 1º LINHA | 2º COLUNA

#media das idades
somaidades = pessoas[0][1] + pessoas[1][1] + pessoas[2][1] + pessoas[3][1]
mediaidades = somaidades / 4

#homem mais velho
homem_mais_velho = None
idade_maxima = -1

for p in pessoas:
    nome, idade, sexo = p # aqui voce descompacta a matriz, deixando em variaveis separadas
    
    if sexo == 'M':  # Se for homem
        if idade > idade_maxima:
            idade_maxima = idade
            homem_mais_velho = nome


mulher20 = 0

for m in pessoas:
    nome, idade, sexo = m # aqui voce descompacta a matriz, deixando em variaveis separadas
    
    if sexo == 'F':  # Se for homem
        if idade < 20:
            mulher20 += 1


# Mostrando resultado

if homem_mais_velho:
    print("O homem mais velho é {} com {} anos".format(homem_mais_velho, idade_maxima))
else:
    print("\nNão há homens no cadastro!")

print("A media das idades dos usuarios é {} anos".format(mediaidades))

print("Na lista possui {} mulheres com menos de 20 anos".format(mulher20))