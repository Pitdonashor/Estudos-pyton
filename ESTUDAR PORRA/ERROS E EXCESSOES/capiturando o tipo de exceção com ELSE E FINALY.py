
while True:
    try:
        nr = int(input("Digite um numero: "))
        s = nr * 3
        print (s)
        q = 12 / s
        print (q)
    
    except ValueError:
        print("Entre com um numero valido") 

    except ZeroDivisionError:
        print("O numero nao pode ser ZERO") #except pode ser usado com mais filtros de erros
    
    else:
        print("emtrou no else")#else se nao for nenhum dos dois erros anteriores
        

        break
    
    finally:
        print("Entrou no finaly" )#sempre passa pelo finaly, pode sinalizar algo que sempre queira que execute