jogo = []

from random import randint




quantidade = int(input("Quantos jogos voce quer que eu sorteie ?: "))

for i in range(0,quantidade):
    sorteio = randint(0, 60), randint(0, 60), randint(0, 60), randint(0, 60), randint(0, 60), randint(0, 60),
    jogo.append(sorteio)
    print(f"jogo {i + 1}: {jogo}")
    jogo.clear()


