num = int(input("digite um numero INTEIRO\n"))
print("""Escolha uma das bases para conversão
[1] - CONVERTER PARA BINARIO
[2] - CONVERTER PARA OCTAL
[3] - CONVERTER PARA HEXADECIMAL""")
opçao = int(input("Sua opção: "))

if opçao == 1:
    print("{} convertido para BINARIO fica = {}".format(num, bin(num)))#possui conversores automaticos
elif opçao == 2:
    print("{} convertido para OCTAL fica = {}".format(num, oct(num)))#possui conversores automaticos
elif opçao == 3:
    print("{} convertido para HEXADECIMAL fica = {}".format(num, hex(num)))#possui conversores automaticos