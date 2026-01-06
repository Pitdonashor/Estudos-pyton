homem = 0
mulher20 = 0
idade18 = 0
c = 'S'
while c == 'S':
    idade = int(input("Qual sua idade ?:\n "))
    sexo = input("Qual seu sexo M/F:\n ").upper()
    c = input("quer continuar ? S / N \n").upper()

    if sexo == 'M':  #aqui voce ja atribui a primeira pessoa e se for Masculino
        homem += 1

    if idade < 18:
        idade18 += 1

    if sexo == 'F' and idade < 20:
        mulher20 += 1 # incrementa mulher 20


print(f"{idade18} Pessoas tem mais de 18 asnos")
print(f"{homem} Homens foram cadastrados")
print(f"{mulher20} Mulheres abaixo de  20 anos")