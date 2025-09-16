
#minha logica certa, porem se digitar algo diferente o laço tem q repetir ate digitar oq foi pedido
sexo = parada = idade = ''
contidade = conthomem = muiemenodvint = 0

while True:
    print('CADASTRO DE USUÁRIO:')
    idade = int(input('Digite sua idade: '))
    sexo = str(input('Digite seu sexo: [M/F] ')).upper()
    print('CADASTRO FEITO!')
    parada = str(input('Quer fazer mais um cadastro? [S/N]')).upper()

    if parada == 'N':
        break
    if idade > 18:
        contidade += 1  
    if sexo == 'M':
        conthomem += 1
    if sexo == 'F' and idade < 20:
       muiemenodvint += 1      

print(f'Contabilizando, Pessoas Maiores de 18: {contidade}') 
print(f'Homens cadastrados: {conthomem}')
print(f'Mulheres com menos de 20 anos: {muiemenodvint}')   



#lógica guanabara

