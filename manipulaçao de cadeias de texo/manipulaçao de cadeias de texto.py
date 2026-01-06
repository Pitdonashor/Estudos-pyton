nome = str("Meu Nome é samuel")
espaços = str("   Aprenda Espaços  ")
nomeseparado = str("['Meu', 'Nome', 'é', 'samuel']")

print("{}".format(nome[0]))

print("{}".format(nome[0:2]))# a casa 2 é o "u", porem o : para uma casa antes para completar o "Meu" precisaria ser [2:3] conforme a seguir

print("{}".format(nome[0:3]))

print("{}".format(nome[4:17:2]))#o :2 no final pula duas casas durante a execução

print("{}".format(nome[:3]))# : a esquerda vai do inicio

print("{}".format(nome[3:]))# : a direita vai ate o final

print("{}".format(nome[0::3]))# pula de 3 em 3


#ANALISE STRING
print(len(nome))#funçao mostra o comprimento, cada micro espaço
print(nome.count('e'))#conta quantas vezes aparecem "e" na frase
print(nome.count('e',4,17))#conta quantas vezes aparecem "e" na frase entre 4 ate 17
print(nome.find('mue'))#indica onde começou oque esta sinalizado, ex "mue" começa em 13
print(nome.find('Android'))#se nao possuir na franse ele retorna o valor  -1
print("Nome"in nome)#informa se existe a string "Nome" dentro da frase


#TRANSFORMAÇÃO
print(nome.replace("Nome", "Apelido"))#troca o "Nome" por "Apelido"
print(nome.upper())#fica tudo em maiusculo, oque ja for maiusculo ele mantem
print(nome.lower())#fica tudo em minusculo, oque ja for minusculo ele mantem
print(nome.capitalize())#fica tudo em minusculo, e so o primeiro caractere em MAIUSCULO
print(nome.title())#conta a quantidade de palavras
print(espaços.strip())#remove os espaços inuteis o A passa ser 0
print(espaços.rstrip())#com o r antes do strip, tira os espaços da direita
print(espaços.lstrip())#com o l antes do strip, tira os espaços da esquerda

#divisao
print(nome.split())#cria uma divisao entre os espaços, cria indices todos separados
dividido = nome.split()
print(dividido[0])#da para atribuir o split e mostrar so a palavra que virou o novo 0

#junção
print('-'.join(nome))#traços entre os caracteres e espaços

print("""Neste módulo, vamos aprender operações com String no Python. 
As principais operações que vamos aprender são o 
Fatiamento de String, Análise com len(), count(), find(), 
transformações com replace(), upper(), lower(), capitalize(), 
title(), strip(), junção com join().""")#printa o texto longo

