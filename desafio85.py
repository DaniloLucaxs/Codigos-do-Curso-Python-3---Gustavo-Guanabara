lista = []


for p in range(0, 7):
    valor = int(input('Digite um valor:'))
    lista.append(valor)


print('Valores que são Pares:')
lista.sort()
for valor in lista:
    if valor % 2 == 0:
     print(valor)

 

print('Valores que são ímpares:')
lista.sort()
for valor in lista:
   if valor %2 != 0:
      print(valor)



#lógica guanabara

num = [[],  []] 
valor = 0
for c in range(1,8):
   valor = int(input(f'Digite o {c} valor: '))     
   if valor % 2 == 0:
      num[0].append(valor)
   else:
      num[1].append(valor)



print('-=' * 30)
num[0].sort
num[1].sort
print(f'Os valores pares foram: {num[0]}') 
print(f'Os valores impares foram: {num[1]}')