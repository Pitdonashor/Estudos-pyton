c = 'S'
soma = 0
quantidade = 0
media = 0
maior = 0 
menor = 0
while c == 'S':
    n = int(input("Digite um valor: "))
    soma += n
    quantidade = quantidade + 1
    media = soma / quantidade

    if quantidade == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n

    c = input("quer continuar ? S / N ").upper()


print("A media entre os numeros foi {:.2f}, o MAIOR num ero foi {}, o MENOR numero foi {}".format(media, maior, menor))