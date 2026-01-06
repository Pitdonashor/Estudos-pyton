frase = input(("Digite uma frase com 3 palavras\n"))


maiusculo = frase.upper()

print("a letra A aparece {} vezes na frase".format(frase.count("A")))

print("a primeira letra A aparece na casa {}".format(frase.find("A")))

print("a ultima letra A aparece na casa {}".format(frase.rfind("A")))