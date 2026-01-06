from datetime import datetime
anoatual = datetime.today().year
contador = 0

for c in range (0, 7):
    ano = int(input("Qual o ANO de seu nascimento ?\n"))
    if anoatual - ano >= 21:
        contador += 1 #incremento 1 para cada pessoa que ja atingiu a marioridade

print("{} pessoas ja atingiram a maioridade".format(contador))