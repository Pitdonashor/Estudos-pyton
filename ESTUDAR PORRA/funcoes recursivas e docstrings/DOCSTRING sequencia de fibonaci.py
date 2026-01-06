#docstring
#determina o termo da sequencia de fibonacci
def fibo(n):
    if n == 1 or n == 2:
        return 1
    
    else:
        return fibo (n - 1) + fibo(n - 2 )
    
vfibo = fibo(3)#chamando a funçao com o numero 6
print(vfibo)
print(help(fibo))#esse e o comando para docstring, sinaliza oque digitou como # na funcao
