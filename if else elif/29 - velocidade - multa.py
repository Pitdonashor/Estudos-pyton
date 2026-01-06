velocidade = int(input("Qual foi a velocidade ?\n"))
multa = 7.00
valormulta = (velocidade - 80) * multa


if velocidade >= 80:
    print("Voce ultrapassou o limite de velocidade, foi multado\n")
    print("O valor de sua multa é {:.2f}R$".format(valormulta))

else:
    print("Voce nao ultrapassou o limite de velocidade\n") 