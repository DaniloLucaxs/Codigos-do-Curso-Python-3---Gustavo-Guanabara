from time import sleep #importa tempo de espera pra um programa

# % é sobra de divisão, como é par ou impar o valor é 2 e fazer == a 0, pois se sobrar é impar, se não sobrar é par.



numero = int(input('digite um número e veja se ele é par/ímpar:'))
print('PROCESSANDO...')
sleep(3)

if numero % 2 == 0:
 print('seu número é par')

else:
 print('seu número é impar')