matriz = []
maiorsegunda = 0

for i in range(0, 3):
    numeros = int(input("Digite um valor: "))
    numeros1 = int(input("Digite um valor: "))
    numeros2 = int(input("Digite um valor: "))

    matriz.append([numeros, numeros1, numeros2])


# Exibindo como matriz SE QUISER EXIBIR A MATRIZ
print("\nMatriz 3x3:")   
print(f"[ {matriz[0][0]} ] [ {matriz[0][1]} ] [ {matriz[0][2]} ]")
print(f"[ {matriz[1][0]} ] [ {matriz[1][1]} ] [ {matriz[1][2]} ]")
print(f"[ {matriz[2][0]} ] [ {matriz[2][1]} ] [ {matriz[2][2]} ]")

if matriz[1][0] > matriz[1][1] and matriz[1][0] >  matriz[1][2]:
    maiorsegunda = matriz[1][0]
elif matriz[1][1] > matriz[1][0] and matriz[1][1] >  matriz[1][2]:
    maiorsegunda = matriz[1][1] 
elif matriz[1][2] > matriz[1][0] and matriz[1][2] >  matriz[1][1]:
    maiorsegunda = matriz[1][2] 
 
soma_pares = 0
for linha in matriz:
    for elemento in linha:
        if elemento % 2 == 0: 
            soma_pares += elemento

print(f"Soma dos valores pares é {soma_pares}")

somaterceira = matriz[0][2] + matriz[1][2] + matriz[2][2]

print(f"A soma dos valores da terceira coluna é {somaterceira}")

print(f"O maior valor da segunda coluna é {maiorsegunda}")


