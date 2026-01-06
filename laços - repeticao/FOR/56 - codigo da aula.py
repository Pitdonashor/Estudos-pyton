somaidade = 0
mediaidade = 0          #aqui inicializa as variaveis igual em C
maioridadehomem = 0
nomevelho = " "
mulher20 = 0

for pessoa in range(1, 5):
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    sexo = input("SEXO M/F: ").upper()
    somaidade += idade #voce vai somar todas as idades e atribuir a somaidade
    if pessoa == 1 and sexo == 'M':  #aqui voce ja atribui a primeira pessoa e se for Masculino
        maioridadehomem = idade #aqui voce importa a idade da primeira pessoa
        nomevelho = nome #e o nome da primeira pessoa
    if sexo == 'M' and idade > maioridadehomem: #aqui ele le o resto do loop se os proximos vao ser maior que a primeira
        maioridadehomem = idade #nova idade
        nomevelho = nome #novo nome

    if sexo == 'F' and idade < 20:
        mulher20 += 1 # incrementa mulher 20


mediaidade = somaidade / 4 

print("A media de idade entra as pessoas é {}".format(mediaidade))
print("O Homem mais velho é {}, possui {} anos".format(nomevelho, maioridadehomem))
print("A lista possui {}, mulheres abaixo de  20 anos".format(mulher20))