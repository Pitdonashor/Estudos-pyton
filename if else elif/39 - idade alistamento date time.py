from datetime import datetime

ano = int(input("Qual o ANO de seu nascimento ?\n"))
anoatual = datetime.today().year
idade = anoatual - ano
passou = idade - 18
falta = 18 - idade

if idade > 18:
    print("Ja passou do tempo de seu alistamento")
    print("Voce era para ter se alistado a {} anos atras".format(passou))
elif idade < 18:
    print("Ainda nao esta na hora de seu alistamento")
    print("Faltam {} anos para voce se alistar".format(falta))
else:
    print("esta na hora de seu alistamento")