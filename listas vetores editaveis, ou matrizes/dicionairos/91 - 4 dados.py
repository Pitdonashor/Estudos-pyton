from random import randint
from operator import itemgetter

dado1 = randint(1, 6)
dado2 = randint(1, 6)
dado3 = randint(1, 6)
dado4 = randint(1, 6)

jogo = [{'jogador1':dado1, 'jogador2':dado2, 'jogador3':dado3, 'jogador4':dado4}]

for e in jogo:
    for k, v in e.items():
        print(f"O {k} tirou {v}")
ranking = {}
ranking = sorted(e.items(), key=itemgetter(1))
print(ranking)
for i, v in enumerate(ranking):#se utiliza a organizaçao de lista ja que se tornou uma lsita
    print(f"{i + 1} lugar: {v[0]} com {v[1]}")