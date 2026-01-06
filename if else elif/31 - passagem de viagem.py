distancia = int(input("Qual a distancia da viagem ?\n"))

ate200 = distancia * 0.50
acima200 = distancia * 0.45


if distancia <= 200:
    print("O valor de sua passagem é {:.2f}R$\n".format(ate200))
else:
    print("O valor de sua passagem é {:.2f}R$\n".format(acima200))