sexos = ('M', 'F')
s = ''
 
while s not in sexos: 
 s =  str(input('Digite seu sexo entre : [M/F]')).upper()
 if s in sexos: 
   print('sexo {} anotado com sucesso!'.format(s))
 else:
   print('dados inválidos digita entre [M/F] fiot!')


