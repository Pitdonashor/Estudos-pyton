salario = int(input("Qual o valor do seu salario atual\n"))
desconto = 15 / 100 * salario
valor = salario + desconto 


print("o seu salario de {:.2f}R$, passa a ser de {:.2f}R$ com os 15% de aumento".format(salario, valor))