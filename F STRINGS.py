
c = 0
tentativa = 0
soma = 0
while True:#o true deixa o loop infinito

    c = int(input("Digite um valor, digite 999 para parar: "))
    if c == 999:
        break #aqui breca o loop porem as contagens ja foram feitas
    soma += c
    tentativa = tentativa + 1

print("{} tentativas, a soma é {}".format(tentativa, soma)) #sem F strint
print(f"{tentativa} tentativas, a soma é {soma}")