estado = {}
brasil = []


while True:
    estado['uf'] = input("Unidade federativa: ")
    estado['sigla'] = input("Sigla do estado: ")
    brasil.append(estado.copy())
    break



for e in brasil:#printa dividido as linhas
    print(e)

print("\n")

for e in brasil:
    for k in e.items():
        print(k)