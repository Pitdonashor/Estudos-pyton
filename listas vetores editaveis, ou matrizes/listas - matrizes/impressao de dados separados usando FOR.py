pessoas = [['Samuel', 27, 'M'], ['Maria', 25, 'F'], ['Marcos', 30, 'M'], ['Leticia', 35,'F']]

print(pessoas[0])#aqui o pessoas[0] te da a primeira lista da lista composta,
print("\n")

for p in pessoas:#aqui P pega cada algarismo nao a lista toda, sendo assim se colocar p[0] ele da so os termos da COLUNA 0
    print(p[0]) #por conta do loop ler toda a lista como um item so
print("\n")

#da mesma forma que e possivel formatar a impressao 

for p in pessoas:
    print(f"{p[0]} tem {p[1]} anos e é do sexo {p[2]}")

