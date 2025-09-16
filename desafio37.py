vusuario = int(input('digite um número inteiro:'))
vescolha = int(input('CONVERTER VALOR PRA BINÁRIO DIGITE 1\n PRA OCTADECIMAL DIGITE 2 \n PARA HEXADECIMAL DIGITE 3\n'))



b = bin(vusuario)
o = oct(vusuario)
h = hex(vusuario)


if vescolha == 1: 
  print('seu valor em binário é: {} '.format(b [2:]))

elif vescolha == 2:
  print ('seu valor em octadecimal é : {} '.format(o [2:]))  

elif vescolha == 3: 
  print('seu valor em hexadecimal é :{}'.format(h [2:]))  

else: 
  print('digite entre 1, 2 e 3!')