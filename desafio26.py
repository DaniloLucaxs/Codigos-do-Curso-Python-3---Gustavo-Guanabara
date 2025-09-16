#faça um programa que leia uma frase pelo teclado e mostre: quantas vezes aparece a letra A, em que posição ela aparece a primeira vez,
# em que posição ela aparece a última vez

frase = str(input('Digite uma frase:').strip())
#rfind mostra a ultima ocorrência, ja a find mostra a primeira ocorrencia

trans = frase.upper()

quantosatem = trans.count('A')
primeiraa = trans.find('A')+1
ultimaa = trans.rfind('A')+1

print('bem, aparece a letra A {} vezes \n já a primeira vez aparece na posição {} \n já a ultima vez na posição {}'.format(quantosatem,primeiraa,ultimaa))


