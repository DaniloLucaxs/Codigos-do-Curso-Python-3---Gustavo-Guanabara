#sistema que lê números e faz a soma ignorando o 999, Essa foi minha lógica!!

cont = soma = n = 0
while True:
   n = int(input('Digite um número:'))
   if n != 999:
      cont +=1
      soma +=n
   if n == 999:
      break   
       
print(f'Você DIGITOU {cont} valores, a soma de todos ignorando o flag é: {soma}')   


#resolução guanabara

soma = cont = 0

while True:
   n = int(input('Digite um valor, (999 pra parar):'))
   if n == 999:
      break
   cont += 1
   soma += n

print(f'A soma dos {cont} é: {soma}')




    