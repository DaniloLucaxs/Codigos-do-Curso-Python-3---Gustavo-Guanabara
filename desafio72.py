sequencia = ('zero' , 'um' , 'dois' , 'três' , 'Quatro', 'Cinco', 'Seis', 'sete' , 'Oito' , 'Nove' , 'Dez ' , 'Onze' , 'Doze' , 'Treze' , 'Quatorze', 'Quinze' , 'Dezesseis', 'Dezessete', 'Dezoito', 'Dezenove', 'Vinte' )


n = 0

while True:
 n =  int(input('Digite um valor entre 0 e 20: '))
 if 0 <= n <= 20:
  break
 
 else:
  print('Erro, digite novamente:')


print(f' você digitou o número {sequencia[n]}')
