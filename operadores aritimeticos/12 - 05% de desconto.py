produto = int(input("Qual o valor do produto deseja receber os 05% de desconto\n"))
desconto = 5 / 100 * produto
valor = produto - desconto 


print("O valor de {:.2f}R$, com o desconto de 05% cai para {:.2f}R$".format(produto, valor))