


'''pt = int(input('Digite um int para ser o primeiro termo de uma PA:'))
r = int(input('Digite um int para ser a razão de uma PA:')) 

termo = pt
contatermos = 0
totaltermos = 10 
maistermos  = 1 
atualizados = 0


while contatermos < totaltermos:
    
 contatermos +=1 
 guardatermo +=1  
 atualizados = totaltermos + maistermos
 print(termo)
 maistermos = int(input('Quantos termos a mais vc quer ver?')) 
 termo += r'''






     
     
pt = int(input('Digite um int para ser o primeiro termo de uma PA: '))
r = int(input('Digite um int para ser a razão de uma PA: '))

termo = pt
contatermos = 0
totaltermos = 10
maistermos = 1  # só para entrar no laço
mostratermofinal = 10

while maistermos != 0:
    while contatermos < totaltermos:
        print(termo)
        termo += r
        contatermos += 1
    maistermos = int(input('Quantos termos a mais você quer ver? '))
    mostratermofinal += maistermos
    totaltermos +=  maistermos

print('FIM! totalizando foram mostrados {} termos'.format(mostratermofinal))


