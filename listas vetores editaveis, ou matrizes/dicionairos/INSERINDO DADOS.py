estado = {}
brasil = []


for c in range(0, 3):
    estado['uf'] = input("Unidade federativa: ")
    estado['sigla'] = input("Sigla do estado: ")
    brasil.append(estado.copy())



for e in brasil:#printa dividido as linhas
    print(e)

print("\n")

for e in brasil:
    for v, k in e.items():
        print(k, v)