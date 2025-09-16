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