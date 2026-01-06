lanche = ("hamburguer", "suco", "pizza", "pudim")

for comida in lanche: #para cada comida em lanche
    print(f"Eu vou comer {comida}")#vai imprimir cada termo da tupla

print("Comi para caramba!")
print("\n")
print("\n")
print("\n")


#outro metodo, tambem enumera as posiçoes

for c in range (0, len(lanche)): #termo len le a quantidade de termos na tupla lanche
    print(f"eu vou comer {c} {lanche[c]}")#resltado e o mesmo

print("Comi para caramba!")

print("\n")
print("\n")
print("\n")

#enumerando as posiçoes

for pos, comida in enumerate(lanche): #o comando pos, e enumerate lança as posiçoes na tupla
    print(f"Eu vou comer {pos} {comida}")#vai imprimir cada termo da tupla

print("Comi para caramba!")