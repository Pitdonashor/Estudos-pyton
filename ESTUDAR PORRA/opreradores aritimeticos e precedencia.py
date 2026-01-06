#5 + 2 == 7 #soma
#5 - 2 == 3 #subtração
#5 * 2 == 10 #multiplicação
#5 / 2 == 2,5 #divisao
#5 ** 2 == 25 , tambem da para fazer "pow(5,2)" #potenciação, 5 elevado a 2
#5 // 2 == 2 #divisao inteira, 
#5 % 2 == 1 #resto da divisao,
#raiz quadrada ex de 81**(1/2) == 9, de 5 25**(1/2) == 5
#possivel multiplicar string ex 'oi'*5 = oioioioioi

#ordem de precedencia

#1º ( )
#2º ** - pow(numero,numero)
#3º * , / , // , % , faz quem aparece primeiro
#4º + , -

n1 = int(input("um valor: "))
n2 = int(input("outro valor: "))
s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2
print("a soma é {}, o produto é {}, a divisao é {:.3f}".format(s, m, d))#para casas decimais sinaliza {:.quantidade de casas f}
print("divisao inteira {} e potencia {}".format(di, e))