


leia = 0
tentativas = 0
soma = 0

while leia != 999:
    leia = int(input('Digite um número inteiro:  999 pra parar...'))
    if leia != 999:
     soma += leia  
     tentativas += 1
  
 


print('Você digitou 999 o sistema parou, foram {} números digitados e a soma é: {} '.format(tentativas,soma))  
