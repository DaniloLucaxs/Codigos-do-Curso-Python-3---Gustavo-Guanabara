cont = 0
n = ''
para = 0
sim = ('S')
nao = 'N'
simounao = 'N'


while n != 0:
  
  
    n = int(input('Digite um número: '))
    simounao = str(input('Quer continuar? [S/N] :')).upper()
    cont +=1
    while n != nao:
        n = int(input('Digite um número: '))
    
   
     
    
     
    

print('você digitou {} números, fim.'.format(cont)) 