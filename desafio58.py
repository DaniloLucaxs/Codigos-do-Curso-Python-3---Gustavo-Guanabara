'''from random import randint

sorteio = randint(0,10)
user = ''
tentativas = 0

print('Adivinhe o número Secreto!')

while user != sorteio:
 user = int(input('Digite Um Número inteiro entre 0 a 10:'))  
 tentativas += 1
 if user == sorteio:
    print('Você digitou {} e GANHOU! Foram {} tentativas até a vitoria!'.format(user,tentativas))

 elif user >= sorteio:
   print('perdeu, o número é menor...')    

 elif user <= sorteio:
   print('perdeu, o número é maior...')  

 else:
    print(' Erro, digite entre 0 a 10...')'''



from random import randint 


computador = randint(0,10)
print('sou seu pc e pensei em um numero de 1 a 10...')
print('será que vc adivinha?')
acertou = False
palpites = 0
while not acertou:
    jogador = int(input('Qual é seu palpite?'))
    palpites += 1
    if jogador == computador:
        acertou = True
    else:
       if jogador < computador:
        print('Mais.. tente mais uma vez..')
       elif jogador > computador:
        print('menos tente mais uma vez..')   

print('Acertou com {} tentativas. Parabéns!'.format(palpites))

