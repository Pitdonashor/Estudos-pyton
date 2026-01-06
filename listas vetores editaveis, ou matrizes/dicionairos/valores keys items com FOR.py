
filme = {'titulo':'Star Wars','ano':1977,'direto':'George Lucas'}

for k in filme.keys():
    print(k)

print("\n")
print("\n")

for k in filme.values():
    print(k)

print("\n")
print("\n")

for k, v in filme.items(): #items tem todos
    print(f"O {k} é {v}")