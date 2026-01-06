palavras = ("frango", "samuel", "Refrigerante","Pao", "Queijo")

for p in palavras:  #PARA CADA "p" NA TUPLA "palavras", O LOOP VAI IMPRIMIR O PRINT A BAIXO, "p" RECEBE O VALOR DE CADA palavra DA TUPLA
    print(f"\nNa palavra {p}\ntemos: ") #atribui a "p" as palavras em cada loop.

    for letra in p: #AQUI O LOOP CONTINUA A CADA LOOP DE CIMA, OU SEJA A CADA "palavra", E ATRIBUI "letra" A "p"
        if letra in "aeiou":
            print(letra, end=" ")