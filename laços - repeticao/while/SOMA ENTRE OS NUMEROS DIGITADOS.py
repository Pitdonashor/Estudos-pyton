
c = 0
tentativa = 0
soma = 0
while c != 999:

    c = int(input("Digite um valor, digite 999 para parar: "))
    soma += c
    tentativa = tentativa + 1

print("{} tentativas, a soma é {}".format(tentativa - 1, soma - 999))