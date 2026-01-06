galera = []#outra para sinalizar os dados
dado = []#cria uma lista para pegar os dados
maior = menor = 0
for i in range(0,3):
    dado.append(input("Nome: "))
    dado.append(int(input("Idade: ")))
    galera.append(dado[:])#apos coletar os dados na lista DADO, ele cada dado para a sublista GALERA
    dado.clear()#exclui a lista dado,

print(galera)#exibe a lista que copiou os dados

print("\n")

#tambem possivel exibir com dados separados

for d in galera:#no FOR le a lista toda e armazena o dado em "d"
    if d[1] >= 21: #aqui esta verificando na coluna 1 da lista as idades
        print(f"{d[0]} é maior de idade") #aqui a coluna 0 com os nomes
        maior += 1
    else: 
        print(f"{d[0]} é menor de idade")
        menor += 1

print(f"Temos {maior} pessoas maiories e {menor} pessoas menores")