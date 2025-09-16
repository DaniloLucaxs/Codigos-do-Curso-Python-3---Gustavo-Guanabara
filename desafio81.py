
lista = []
cont = 1


while True:
   vuser = int(input('Digite um valor:'))
   lista.append(vuser)
   continua = str(input('Quer continuar? [S/N] : ')).upper()
   if continua == 'S':
    cont += 1
   else:
     break
   
decrescent = lista.sort(reverse=True)
lista.sort(reverse=True)

#quero saber como mostra se o número 5 ta na lista


print(f'Foram digitados {cont} valores')
print(f'na ordem descrescente: {lista}')
if 5 in lista:
     print('seu valor 5 ta na lista')
else:
     print('seu valor 5 não ta na lista')  
   
