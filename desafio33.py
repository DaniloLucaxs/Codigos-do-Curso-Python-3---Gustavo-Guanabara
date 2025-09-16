#programa le 3 numeros e mostra qual é o maior e qual é o menor!

v1 = int(input('digite o valor 1:'))
v2 = int(input('digite o valor 2: '))
v3 = int(input('digite o valor 3: '))


maior = max(v1,v2,v3)

menor = min(v1,v2,v3)


if menor:
    print('seu menor numero é:{} '.format(menor))

else: maior > menor
 
print('o maior numero é: {} '.format(maior))

