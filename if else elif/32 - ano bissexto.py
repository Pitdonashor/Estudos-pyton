ano = int(input("Que ano quer analizar ?\n"))

#Chama-se ano bissexto o ano ao qual é acrescentado um dia extra, ficando com 366 dias, 
#um dia a mais do que os anos normais de 365 dias, 
#ocorrendo a cada quatro anos exceto anos múltiplos de 100 que não são múltiplos de 400

if ano % 4 == 0 and ano % 100 !=0 or ano % 400:
    print("O Ano {} é BISSEXTO".format(ano))
else:
    print("O Ano {} nao é BISSEXTO".format(ano))