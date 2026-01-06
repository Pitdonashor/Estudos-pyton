def fatorial(n):
    if n == 0 or n == 1:#fatorial de 0 e 1 é 1
        return 1
    else:
        return n*fatorial(n-1) # <-  SE ATENTE A ISSO AQUI 
    

vfat = fatorial(5)#chamando a funcao 
print(f"resultado recursiva: {vfat}")


#OBS, FUNCAO RECURSIVA PRECISA TER PARADA
