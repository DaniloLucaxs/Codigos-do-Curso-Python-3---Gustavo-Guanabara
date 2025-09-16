listagem = ('Pão', 1, 'Cebola', 1, 'Leite', 3.50, 'Batata Doce', 5.50, 'Frango', 10.00)

print('-' * 40)
print(f'{"LISTA DE PREÇOS":^40}')
print('-' * 40)
for i in range(0, len(listagem), 2):
    print(f'{listagem[i]:.<30} R${listagem[i+1]:>7.2f}')
print('-' * 40)