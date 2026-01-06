alunos = []
contador = 0
c = 'S'
while c == 'S':
    nome = input("Nome: ")
    nota1 = int(input("nota 1: "))
    nota2 = int(input("nota 2: "))
    media = nota1 + nota2
    mediafinal = media / 2


    alunos.append([nome, nota1, nota2, mediafinal])
    c = input("quer continuar ? S / N \n").upper()

print("N°. NOME   MEDIA")
for p in alunos:
    print(f"{contador:<4}{p[0]:<10}{p[3]:>8}")
    contador += 1

nota = int(input("Mostrar notas de qual aluno ?"))

print(f"Notas de {nota} são {alunos[nota][1]} e {alunos[nota][2]} ")