a = 0
for i in range(30):
    if a % 2 == 0:
        a += 1
        continue #o continue para o codigo aqui e reinicia se o if for verdadeiro
    elif a % 5 == 0:
     break #so para se o elif for verdadeiro
    else:
       a += 3#chgou aqui reinicia

print(a)