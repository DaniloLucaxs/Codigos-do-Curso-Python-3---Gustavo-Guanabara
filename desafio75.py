# Minha lógica errada mas foi até aqui q eu cheguei sem chat
'''
guarda = []

for c in range(0, 4):
  n =  int(input('Digite um valor:'))
  guarda.append(n)
if n == 9: 
 print(f'O número 9 apareceu: {guarda.count(9)} vezes.')
else:
  print('Não temos o número 9 na lista!') 
if n == 3:
  print(f'O número 3 ficou na: {guarda.index(3)} posição.')
else:
  print('Não temos o número 3 na lista!')  
print(f'os números guardados foram: {guarda}') 
if n % 2 == 0:
  print(f'Os valores pares digitados foram {n}')
else:
  print('Não temos números pares.')  '''


  #Logica guanabara

num = (int(input('Digite um número: ')),
       int(input('Digite um número: ')),
       int(input('Digite um número: ')),
       int(input('Digite um número: ')))   

print(f'Você digitou: {num}')
print(f'O valor 9 apareceu {num.count(9)} vezes.')
if 3 in num:
     print(f'O valor 3 apareceu na posição {num.index(3) +1}' )
else:
    print('O valor 3 não foi digitado em nenhuma posição')
print('Os valores digitados foram ', end=' ')         
for n in num:
    if n % 2 == 0:
        print(n, end=' ')







