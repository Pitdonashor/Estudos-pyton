def validarcpf (cpf):
    #removendo os caracteres nao numericos
    cpf = ''.join(filter(str.isdigit, cpf))#join junta todos os caracteres por conta da "" vazia, isdigt verificase
                                           #um caractere e um digito numerico, filter filtra os elementos para join

    #verificando se o cpf possui 11 digitos
    if len(cpf) != 11:  #funçao len para contar os caracteres digitados
        return False
    
    #verificando se todos os digitos sao iguais
    if cpf == cpf[0] * 11:
        return False
    

    #calculando o primeiro digito verificador
    soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
    resto = soma % 11

    if resto < 2:
        digitoverificador1 = 0
    else:
        digitoverificador1 = 11 - resto
    
    # Verificando o primeiro dígito verificador
    if int(cpf[9]) != digitoverificador1:
        return False

    # Calculando o segundo dígito verificador
    soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
    resto = soma % 11
    if resto < 2:
        digito_verificador_2 = 0
    else:
        digito_verificador_2 = 11 - resto

    # Verificando o segundo dígito verificador
    if int(cpf[10]) != digito_verificador_2:
        return False

    # CPF válido
    return True
 
# Testando a função
cpf = "165.801.807-91" \
"" \
""
if validarcpf(cpf):
    print(f"O CPF {cpf} é válido.")
else:
    print(f"O CPF {cpf} é inválido.")