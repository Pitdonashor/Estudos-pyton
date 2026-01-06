notaport = float(input("Qual foi sua nota em portugues ?\n"))
notamat = float(input("Qual foi sua nota em matematica ?\n"))

media = notaport + notamat
mediaF = media / 2

if mediaF < 5.0:
    print("nota portugues {}, nota matematica{}, média {}".format(notaport, notamat, mediaF))
    print("REPROVADO")
elif mediaF >= 5.0 and mediaF <= 6.9:
    print("nota portugues {}, nota matematica{}, média {}".format(notaport, notamat, mediaF))
    print("RECUPERAÇÃO")
elif mediaF > 7.0:
    print("nota portugues {}, nota matematica{}, média {}".format(notaport, notamat, mediaF))
    print("APROVADO")