def moverdisco(origem, destino):#funcao de movimento dos discos
    disco = origem.pop() #para remover o ultimo elemento
    destino.append(disco) #emsequencia sinaliza o local para colocar o disco removido anteriormente

def imprimirtorres(torreA, torreB, torreC):
    print(f"A:{torreA}")
    print(f"B:{torreB}")
    print(f"C:{torreC}")
    print()#PULAR LINHA


#RECURSIVIDADE
def torres_de_hanoi_recursivo(num_discos, origem, destino, auxiliar):
   if num_discos == 1:
        moverdisco(origem, destino)
        imprimirtorres(torre_A, torre_B, torre_C)
   else:
        torres_de_hanoi_recursivo(num_discos - 1, origem, auxiliar, destino)
        moverdisco(origem, destino)
        imprimirtorres(torre_A, torre_B, torre_C)
        torres_de_hanoi_recursivo(num_discos - 1, auxiliar, destino, origem)

# Resolvendo o problema recursivamente
num_disco = 6
# Inicializando as torres e os discos
torre_A = list(range(num_disco, 0, -1))
torre_B = []
torre_C = []
# Mostrando o estado inicial
imprimirtorres(torre_A, torre_B, torre_C)
torres_de_hanoi_recursivo( num_disco, torre_A, torre_C, torre_B)