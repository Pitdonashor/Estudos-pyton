numero1 = int(input("Digite o primeiro numero\n"))
numero2 = int(input("Digite o segundo numero\n"))
numero3 = int(input("Digite o terceiro numero\n"))

print("o MENOR numero é:\n")
if numero1 < numero2 and numero1 < numero3:
    print("Primeiro numero é o MENOR numero\n")

if numero2 < numero1 and numero2 < numero3:
    print("Segundo numero é o MENOR numero\n")

if numero3 < numero1 and numero3 < numero2:
    print("Terceiro numero é o MENOR numero\n")


print("o MAIOR numero é:\n")
if numero1 > numero2 and numero1 > numero3:
    print("Primeiro numero é o MAIOR numero\n")
if numero2 > numero1 and numero2 > numero3:
    print("Segundo numero é o MAIOR numero\n")
if numero3 > numero1 and numero3 > numero2:
    print("Terceiro numero é o MAIOR numero\n")