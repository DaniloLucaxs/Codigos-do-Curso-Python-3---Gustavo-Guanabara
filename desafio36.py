#programa pra aprovar emprestimo p compra de casa q le valor dacasa, valor salario, anos , e calcula o valor da prestação mensal, 
# transformando o ano em 12 meses , e sabendo que não pode exceder mais de 30% do salario, senão (else) o emprestimo é negado




vcasa = float(input('Qual é o valor da casa:'))
vsalario = float(input('Qual é o valor do seu salário:'))
vanos = int(input('você vai pagar em quantos anos?'))

meses = vanos * 12

parcelamensal = (vcasa / meses) 


print ('você deve pagar R${:.2f} por mes'.format(parcelamensal))

if parcelamensal <= vsalario * 0.30:   
    print ('você pode pegar emprestimo' )
    

else: 
    print('voce foi negado!')
