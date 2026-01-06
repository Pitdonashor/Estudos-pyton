sexo = input("Digite seu SEXO M / F: ").upper()

while sexo not in 'MmFf':
    
    sexo = input("Dados invalidos, por favor informe seu sexo:")
print("Dados corretos")