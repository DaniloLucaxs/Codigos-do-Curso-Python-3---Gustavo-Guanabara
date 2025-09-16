#descubra o número misterioso!

adivinha = int(input('tente descobrir o número secreto de 1 a 5:'))

numsecreto = 3

if adivinha == numsecreto:
    print('você descobriu o número secreto!')

else:
    print('você errou o número secreto :(')
    print('o número secreto era {}'.format(numsecreto))     