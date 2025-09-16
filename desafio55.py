 #CÓDIGO ERRADO !!!!!  essa foi minha lógica.
print('Sistema que lê peso de 5 pessoas e no fim mostre qual foi o maior e o menor peso')
#maior = 0
#menor = 0
#for c in range(0,  5):
 #   peso =float(input('Digite o Seu Peso em KG:'))
#if  peso > c:
 #   maior += peso
#else: 
 #   menor += peso
#print('o maior peso foi {} e o menor {}'.format(maior, menor))  




#EXERCICIO COMPLETO GUANABARA! 

maior = 0
menor = 0
for c in range(1, 6):
    peso = float(input('Digite o peso da {} pessoa:'.format(c)))
    if c ==1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print('O maior peso lido foi de {}kg'.format(maior))
print('O menor peso lido foi de {}kg'.format(menor))                    
    




