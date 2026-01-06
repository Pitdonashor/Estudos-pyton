
programa = False

while not programa:
        valo1 = int(input("Digite o valor 1: "))
        valor2 = int(input("Digite o valor 2: "))

        print("[1] SOMAR")
        print("[2] MULTIPLICAR")
        print("[3] MAIOR")
        print("[4] NOVOS NUMEROS")
        print("[5] SAIR DO PROGRAMA")
        opcao = int(input("Digite a opçao desejada:"))

        if opcao == 1:
            soma = valo1 + valor2
            print("{} + {} = {}".format(valo1, valor2, soma))
            programa = True

        elif opcao == 2:
            multiplicacao = valo1 * valor2
            print("{} x {} = {}".format(valo1, valor2, multiplicacao))
            programa = True

        elif opcao == 3:
            if valo1 > valor2:
                print("Voce digitou os valores {} e {}".format(valo1, valor2))
                print("O PRIMEIRO valor é maior")
            else: print("O SEGUNDO valor é maior")
            programa = True

        elif opcao == 5:
                print("Saindo do programa")
                programa = True
            

        else: print("Retornando ao inicio...")

