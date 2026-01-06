numero = int(input("Escreva um numero inteiro\n"))
dobro = numero * 2
triplo = numero * 3
raiz = numero**(1/2)
print("Voce escolheu o numero {}\nO dobro dele é {}\nO triplo é {}\nSua raiz quadrada é {:.0f}".format(numero, dobro, triplo, raiz))
#{:.0f} para nao ter casa decimal pois nao precisa