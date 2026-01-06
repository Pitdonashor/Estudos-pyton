profissao = input("Digite a sua profissão\n")

print("O tipo primitivo desse valor é", type (profissao))
print("Só tem espaços ?", profissao.isspace())
print("É numerico ?", profissao.isnumeric())
print("É alfabetico ?", profissao.isalpha())
print("É alfanumerico ?", profissao.isalnum())
print("Esta em maiusculas ?", profissao.isupper())
print("Esta em minusculas ?", profissao.islower())
print("Esta capitalizada ?", profissao.istitle())#primeira maiuscula "nome proprio"