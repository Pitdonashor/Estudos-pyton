valor = int(input("Qual o valor da casa\n"))
salario = int(input("Qual seu salario ?\n"))
anos = int(input("Pretende pagar em quantos anos ?\n"))
meses = anos * 12
parcela = valor / meses
porcentagem = 30 / 100 * salario


print("Suas parcelas vao ser de {:.2f}R$".format(parcela))

if parcela <= porcentagem:
    print("Seu emprestimo foi APROVADO")
else:
    print("Seu emprestimo foi NEGADO")