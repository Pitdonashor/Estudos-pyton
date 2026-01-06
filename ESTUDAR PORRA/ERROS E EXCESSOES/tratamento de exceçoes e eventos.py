#o comando ORD converte a letra para aschi da letra

#EXCESSOES SAO ERROS QUE ACONTECEM NO TEMPO DE EXECUÇAO DO CODIGO

try:
    nr = int(input("Digite um numero: "))
    s = nr * 3
    print (s)
    q = 12 / s
    print (q)

except ValueError:
    print("Entre com um numero valido") #se voce digitar algo errado nao vai interrompero o programa, so vai printar