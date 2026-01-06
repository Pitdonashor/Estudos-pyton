def calculaimc (peso, altura):        #define a funçao, e entre parenteses as variaveis 
    return peso * 100 / (altura * 2)  #o return ja e a conta

peso = eval(input("Digite o peso em KLG: "))   #da para usar INT, EVAL transforma uma string em uma função
altura = eval(input("digite a altura em CM: "))#exemplo eval("2 + 3 * 4") vai imprimir o resultado mesmo sendo uma string

imc = calculaimc (peso, altura) #chama a função

print(f"Imc = {imc:.2f}")