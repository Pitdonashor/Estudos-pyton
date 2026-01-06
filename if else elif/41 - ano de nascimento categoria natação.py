from datetime import datetime


ano = int(input("Qual o ANO de seu nascimento ?\n"))
anoatual = datetime.today().year
idade = anoatual - ano



if idade < 9:
    print("voce esta na categoria MIRIM")
    
elif idade >= 10 and idade <= 14:
    print("voce esta na categoria INFANTIL")

elif idade >= 15 and idade <= 19:
    print("voce esta na categoria JUNIOR")

elif idade == 20:
    print("voce esta na categoria SENIOR")

else:
    print("voce esta na categoria MASTER")