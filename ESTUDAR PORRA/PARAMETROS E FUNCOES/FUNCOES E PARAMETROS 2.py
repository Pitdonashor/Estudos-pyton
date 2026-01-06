def tadximetro(distancia, multiplicador = 1):#esse = 1 atribui valor, porem se passar um novo valor para ele na chamada se torna o valor
    largada = 3                                                 #       
    kmrodado = 2                                                #
                                                                # isso esta tudo dentro da funçao DEF taximetro                    
    valor = (largada + distancia * kmrodado) * multiplicador    #    
            #   3    +    3.5    *     2  =     10 * 2 = 20     #                                   
    return valor #NAO ESQUECER O RETUR                          #

pagamento = tadximetro(3.5, 2)#3.5 é o valor do primeiro parametro "distancia", 2 foi atribuido ao segundo "multiplicador"
#como a função e chamada aqui atribuindo os valores, os calculos sao feitos com base nesses valores

print(pagamento)