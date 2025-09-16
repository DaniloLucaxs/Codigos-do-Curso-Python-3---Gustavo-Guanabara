
'''#minha lógica completamente errada!
from  datetime import date
maisvelho = 0'''
'''print(sistema que le o nome,idade e sexo de 4 pessoas e no final mostre a media de idade
       nome do homem mais velho, quantas mulheres tem menos de 20 anos'''
'''for c in range (0,4):
   n =  str(input('Digite seu nome:'))
   i = int(input('Digite sua idade:'))
   s =  str(input('Digite seu sexo M/F : '))'''

'''if i > c:   
    maisvelho =+1
media =  (n + c) /4

print('{} {} {}'.format(n,i,s))'''


somaidade = 0
mediaidade = 0
maioridadehomem = 0
nomevelho = ''
totmulher20 = 0 
for c in range (1,5):
    print('------{} Pessoa! ------ '.format(c)) 
    n = str(input('Digite seu nome:'))
    i = int(input('Digite sua idade:'))
    s = str(input('Digite seu sexo [M/F] : '))
    somaidade += i 
    if c ==1 and s in 'Mm':
        maioridadehomem = i 
        nomevelho = n
    if s in 'Mm' and i > maioridadehomem:
        maioridadehomem = i
        nomevelho = n    
    if s in 'Ff' and i < 20:
        totmulher20 += 1

mediaidade = somaidade / 4

print('A média de todas as idades é: {}'.format(mediaidade))  
print('O Homem mais velho tem {} Anos e se chama {}'.format(maioridadehomem,nomevelho))
print('Ao todo são {} mulheres q tem menos de 20 anos'.format(totmulher20))  







