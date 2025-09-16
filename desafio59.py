#sistema que le dois valores e mostra um menu na tela : 1 somar, 2 multiplicar, 3 maior, 4 novos numeros e 5 sair do programa

decide = 0 

v1 = int(input('Digite o valor 1:'))
v2 = int(input('Digite o valor 2:'))   
    
while decide != 5:   
 decide = int(input('''          Com os dois valores você quer fazer:
             1 SOMA:
             2 MULTIPLICAÇÃO:
             3 VER O MAIOR:
             4 NOVOS NUMEROS:
             5 SAIR DO PROGRAMA:'''))

 if decide == 1:
   print('Você escolheu a soma entre {} + {} = {}'.format(v1,v2,v1+v2))
 elif  decide == 2:
   print('Você escolheu multiplicação entre {} x {} = {}'.format(v1,v2,v1*v2))
 elif  decide == 3:
    print('Você escolheu o maior entre, resultado: {}'.format(max(v1,v2)))
 elif  decide == 4:
       v1 = int(input('Digite o valor 1:'))
       v2 =  int(input('Digite o valor 2:'))    
 else: 
   print('Inválido, digite novamente!')

print('Até logo!')   


                    

   
     
    

