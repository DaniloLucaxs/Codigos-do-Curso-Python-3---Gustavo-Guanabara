#MINHA LÓGICA
nome = continua = ''
valor = soma = maisdmil = 0
while True:
  nome = str(input('Digite o nome do produto:'))
  valor = float(input('Digite o valor do produto R$:'))
  continua = str(input('Deseja adicionar mais produtos? [S/N]  ')).upper()
  soma +=valor
  if continua == 'S':
   print('Anotado!')
  if continua == 'N':
   break
  if continua not in 'S' and 'N':
   print('Erro! digite novamente')     
  if valor > 1000:
   maisdmil += 1
 
print(f' O valor total gasto é: R${soma}')
print(f' Custam mais de R$1000.00: {maisdmil}')
print(f'falta o nome do produto mais barato porem eu n sei fazer :( não quero pegar cola.. bora pro proximo)') 




#lógica guanabara
total = totmil = menor = cont = 0

while True:
    produto = str(input('Nome do produto: '))
    preço = float(input('Preço: R$ '))
    cont += 1 
    total += preço

    if preço > 1000:
        totmil += 1
    if cont == 1:
        menor = preço    
    else: 
       if preço < menor:
           menor = preço
           barato = produto

    resp = ''
    while resp not in 'SN':
        resp = input('Quer continuar? [S/N] ').strip().upper()
    if resp == 'N':
        break

print('{:-^40}'.format('fim do programa'))
print(f'O total da compra foi {total:.2f}')
print(f'Temos {totmil} produtos custando mais de R$1000.00')
print(f'o produto mais barato foi {barato} que  custa {menor:.2f}')



