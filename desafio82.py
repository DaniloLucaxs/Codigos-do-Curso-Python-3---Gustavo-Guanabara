tabela = []
tabelapar = []
tabelaimpar = []



while True:
   num =  int(input('Digite um número:'))
   continua = str(input('Quer continuar? [S/N]')).upper()
   tabela.append(num)

   if continua == 'S':
    print('Anotado!')
   else: 
    break   
   
   if num % 2 == 0:
    tabelapar.append(num)

   else:
     tabelaimpar.append(num)
   


print(f' a tabela em si é:{tabela}')
print(f'a tabela apenas com seus pares é: {tabelapar}')
print(f'a tabela apenas com seus ímpares é: {tabelaimpar}')   