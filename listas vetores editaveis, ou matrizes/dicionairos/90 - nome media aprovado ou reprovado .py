nome = {}
final = []


while True:
    nome['nome'] = input("Nome: ")
    nome['media'] = float(input("Media: "))
    final.append(nome.copy())
    break


for e in final: #para cada {} ele vai fazer o loop, por isso imprime 2
   for k, v in e.items():
    print(f"O {k} é igual a {v}")

if final[0]['media'] >= 7:
   print("Situação = APROVADO")
else:
    print("Situação = REPROVADO")