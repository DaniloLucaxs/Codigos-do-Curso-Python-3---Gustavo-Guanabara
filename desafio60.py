#feito com o for

'''ft = int(input('Digite um valor pro fatorial:'))
resultado = 1
print(f'{ft}! = ', end='')
for c in range(ft , 0,  -1):
 print(c, end=' x ' if c > 1 else '= ')
 resultado *= c

print(resultado) '''


# Jeito mais simples com a biblioteca math 

'''from math import factorial

v = int(input('Digite um número para ver o fatorial:'))

f = factorial(v)

print('O fatorial de {} é : {}'.format(v,f))'''


#feito com o while


n = int(input('Digite o valor para ser o seu fatorial:'))
c = n
f = 1


print(' Calculando {}! = '.format(n), end='')
while c > 0:
    print('{}'.format(c), end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c
    c -= 1
print('{}'.format(f))



