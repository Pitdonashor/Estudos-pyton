def taximetro(distancia):
    def calculamut():     
        if distancia < 5:        #valor co multiplicador vai depender da distancia
            return 1.2
        else:
            return 1 
        

    multiplicador = calculamut()
    largada = 3
    kmrodado = 2

    valor = (largada + distancia * kmrodado) * multiplicador
    return valor



dist = int(input("Qual a distancia a ser percorrida em KM: "))
pagamento = taximetro(dist)#aqui é como no outro exemplo que vc ja deu o valor de distancia, nesse caso ficou para inserir, e utilizar
print(f"O valor a pagar é R${pagamento:.2f}")  #o da variavel inserida