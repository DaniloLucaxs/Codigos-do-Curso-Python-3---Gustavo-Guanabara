#faça um programa que leia um numero de 0 a 9999 e mostre na tela cada um dos digitos separados.

valor = (input('digite um numero entre 0 e 9999:'))

valor = valor.zfill(4)


fatiauni = (valor[3])
fatiadez = (valor[2])
fatiacen = (valor[1])
fatiamilha = (valor[0])

print ('em unidade é {} \n  dezena é {} \n centena é {} \n e milhar é {} '.format(fatiauni,fatiadez,fatiacen,fatiamilha))