
valores = []


while True:
 vuser = (int(input('Digite um valor:')))
 
 
 if vuser in valores:
  print('valor duplicado!! não é possivel add ')
 else:
  valores.append(vuser)
 continua = str(input('Deseja continuar? [S/N] :')).upper()
 if continua == 'N':
  break
valores.sort()
print(f'Finalizando, os valores organizados são: {valores}')  
  