frase = input("Digite uma frase: ")

separar = frase.split()#primeiro divide as palavras da frase
juntar = "".join(separar)#depois junta com um espaço vazio " "

print("{}\n".format(juntar))