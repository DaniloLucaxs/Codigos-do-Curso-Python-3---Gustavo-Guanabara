# minha logica sem maior e menor

'''resp = 'S'
cont = 1
while resp in 'S':
 num = int(input('Digite um número:'))

 resp = str(input('Quer continuar? [S/N]')).upper()
 if resp == 'S':
  cont += 1
  soma += num

  
   
  
else:
 print('foram digitados {} números média entre eles é {} .'.format( cont, (soma+num) / cont))'''



resp = 'S'
cont = 0
soma = 0
maior = menor = None

while resp in 'S':
    num = int(input('Digite um número: '))
    soma += num
    cont += 1

    if cont == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num

    resp = input('Quer continuar? [S/N] ').strip().upper()

print('Foram digitados {} números. Média entre eles é {:.1f}.'.format(cont, soma / cont))
print('O maior número foi {} e o menor foi {}.'.format(maior,menor))
  

