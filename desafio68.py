#forma simples porem pode deixar o usuário confuso.

from random import randint
maquina = randint(1,10)
user = ''

print('Jogue impar ou par com a máquina! DIGITE 1 PARA IMPAR, E DIGITE 2 PARA PAR.')

while True:
 user = int(input('Digite um valor:'))
 
 if user != maquina:
   break
 if user == maquina:
   print(f' a máquina escolheu: {maquina} e você ganhou!!')
 else:
   print('Erro, digite novamente.')

print(f'Fim, a máquina escolheu: {maquina} você perdeu.')



#forma mais adequada, cobrindo todas as possibilidades.

from random import randint 
cont = 0
poui = ''
user = ''
while True:
 sorteio = randint(0,10)
 user = (int(input('Digite um valor:')))
 poui = (str(input('Par ou Ímpar [P/I]  '))).upper()

 if (user + sorteio) % 2 == 0 and poui == 'P':
  print(f'você jogou {user} e a máquina {sorteio}. a soma é: {user+sorteio} deu par. você escolheu {poui}')
  print('você VENCEU!') 
  cont+=1
  

 elif (user + sorteio) % 2 != 0 and poui == 'I':
  print(f'você jogou {user} e a máquina {sorteio}. a soma é: {user+sorteio} deu impar. você escolheu {poui}')
  print('você VENCEU')
  cont+=1

 else:
  print(f'você jogou {user} e a máquina {sorteio} total deu {user+sorteio} você queria {poui} e isso não aconteceu...')
  print('Você PERDEU LIXO!') 
  break
 
 
#forma da lógica do guanabara

from random import randint
v = 0
while True:
    jogador = int(input('Digite um valor:'))
    computer = randint(0,10)
    total = jogador + computer
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Par ou Ímppar? [P/I]  ')).strip().upper()[0]
    print(f' você jogou: {jogador} e a máquina: {computer}. O total foi: {total}')
    print('DEU PAR' if total % 2 == 0 else 'DEU IMPAR')
    if tipo == 'P':
        if total % 2 == 0:
            print('você VENCEU!')
            v =+ 1
        else:
            print('Você PERDEU!') 
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print('Você VENCEU!')
            v =+ 1
        else:
            print('Você PERDEU!')
            break       
    print('Vamos tentar novamente...')


print(f'GAME OVER! você venceu {v} vezes...')       

 






  

