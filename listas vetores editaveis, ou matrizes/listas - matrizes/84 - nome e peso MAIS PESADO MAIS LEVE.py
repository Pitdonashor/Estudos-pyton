pessoas = []
cadastros = pesados = leves = 0
nomespesados = []
nomesleves = []
c = 'S'
while c == 'S':
    nome = input("Nome: ")
    peso = int(input("Peso: "))
    cadastros += 1

    #mais pesados
    if cadastros == 1:
        pesados = peso
    if peso > pesados:
        pesados = peso

    #mais leves
    if cadastros == 1:
        leves = peso
    if peso < leves:
        leves = peso

    c = input("quer continuar ? S / N \n").upper()
    pessoas.append([nome, peso])
    if peso == pesados:
        nomespesados.append(nome)
    if peso == leves:
        nomesleves.append(nome)


print(f"Ao tododo, {cadastros} foram cadastrasdas")
print(f"O maior peso foi de {pesados}. dos colaboradores {nomespesados}")
print(f"O menor peso foi de {leves}, dos colaoraroes {nomesleves}")
