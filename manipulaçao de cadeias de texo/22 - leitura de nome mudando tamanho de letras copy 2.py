nome = input(("Qual o seu nome completo ?"))

separado = nome.split()

print("Nome com todas as letras maiusculas:")
print(nome.upper())

print("Nome com todas as letras minusculas:")
print(nome.lower())

print("Qantas letras tem o primeiro nome")
print(len(separado[0]))
