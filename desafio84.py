
'''limpa = []



while True:
 nome = (str(input('Nome: ')))
 peso = (float(input('Peso: ')))
 continua = str(input('Quer continuar? [S/N] '))

 limpa.append([nome,peso])


 if continua.upper() == 'N':
  break

 elif continua.upper() == 'S':
  print('Anotado') 

 else:
  print('Digite entre [S/N] ')


#mostrando pessoas cadastradas!
print(f'Você cadastrou {len(limpa)} pessoas.. ')

#verificando pesados
print('Listagem dos Pesados: ')
for p in limpa:
   if p [1] >= 100:
     print(f'{p[0]} tem {p[1]}Kg e é Pesado!')

#verificando não pesados
print('Listagem das pessoas mais leves:')
for p in limpa:
  if p [1] < 100:
   print(f'{p[0]} tem {p[1]}Kg e Não é tão pesado!')'''



#solução guanabara:   

temp = []
princ = []
mai = men = 0

while True:
    temp.append(str(input('Nome:')))
    temp.append(float(input('Peso:')))
    if len(princ) == 0:
        mai = men = temp[1]
    else:
        if temp[1] > mai:
            mai = temp[1]  
        if temp[1] < men:
            men = temp[1]      
    princ.append(temp[:])
    temp.clear()

    resp = str(input('Quer continuar? [S/N] '))
    if resp in 'Nn':
        break
print('-=' * 30)
print(f'Os dados foram {princ}')    
print(f'Ao todo você cadastrou: {len(princ)} pessoas.')
print(f'O maior peso foi o de: {mai} Kg')
for p in princ:
    if p[1] == mai:
        print(f'[{p[0]}]')

print(f'O menor peso foi o de: {men} Kg')
for p in princ:
    if p[1] == men:
        print(f'[{p[0]}]')

print()


