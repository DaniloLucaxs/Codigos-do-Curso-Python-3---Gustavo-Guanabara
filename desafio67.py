
#explicação while true: basicamente é um laço infinito, não finaliza com comando algum
# coloquei um if = se dentro do while pedindo pra parar se determinada ação acontecer. minha logica

while True:
 n = int(input('Digite um valor e veja sua tabuada:'))
 if n < 0:
  break 
 for c in range(1, 11):
   print (f'{n} x {c} = {n*c}')
   
     
print('fim, você digitou um número negativo.')   


#lógica guanabara: 

while True:
 n = int(input('Quer ver a tabuada de qual valor? '))
 print('-' * 30)
 if n < 0:
  break
 for c in range(1, 11):
  print(f'{n} x {c} = {n*c}')

print('-' * 30)
    