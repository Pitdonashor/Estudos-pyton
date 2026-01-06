palavras = ("frango", "samuel", "Refrigerante","Pao", "Queijo")

for p in palavras:  #for = PARA cada "p" na lista PALAVRAS, ou seja P recebe cada palavra
    print(f"\nNa palavra {p}\ntemos: ") #atribui a "p" as palavras em cada loop
    for letra in p:
        if letra in "aeiou":
            print(letra, end=" ")