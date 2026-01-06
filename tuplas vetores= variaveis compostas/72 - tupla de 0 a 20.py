tupla = ("ZERO", "UM", "DOIS", "TRES", "QUATRO", "CINCO", "SEIS", "SETE", "OITO", "NOVE", "DEZ", "ONZE", "DOZE", "TREZE", "QUATROZE", "QUINZE", "DEZESEIS", "DEZESETE", "DEZOITO", "DEZENOVE", "VINTE")

numero = int(input("Digite um NUMERO INTERIO ENTRE 0 e 20:\n"))

while True:
    if numero >= 0 and numero <=20:
        print(f"Voce digitou o numero {tupla[numero]}")
        break
    else:
        print("Numero invalido tente novamente\n")
        numero = int(input("Digite um NUMERO INTERIO ENTRE 0 e 20:\n"))