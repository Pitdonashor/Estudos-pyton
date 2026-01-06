altura = int(input("Qual a altura da parede que deseja pintar EM METROS?\n"))
largura = int(input("Qual a largura da parede que deseja pintar EM METROS ?\n"))


m2 = altura * largura
litros = m2 / 2


print("Com a parede possuindo {}m de largura, e {}m de altura\nA area total fica {}m2, sendo necessarios {} litros de tinta".format(largura, altura, m2, litros))