
while True:
    try:
        nr = int(input("Digite um numero: "))
        s = nr * 3
        print (s)
        q = 12 / s
        print (q)
        
        break
    
    except ValueError:
        print("Entre com um numero valido") 

    except ZeroDivisionError:
        print("O numero nao pode ser ZERO") #except pode ser usado com mais filtros de erros