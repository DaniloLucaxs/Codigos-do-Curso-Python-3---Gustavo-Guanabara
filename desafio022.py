#crie um programa que leia o nome completo de uma pessoa e mostre: o nome com todas as letras maiusculas,o nome com todas as
# letras minusculas, quantas letras
# ao todo sem considerar espaços , quantas letras tem o primeiro nome

nomeusuario = input('digite o seu nome completo:')

#deixa mauisc
maiusc = nomeusuario.upper()
#deixa minusc
minusc = nomeusuario.lower()
#conta caracter tirando espaço
contatiraespaco = len(nomeusuario.replace(' ',''))
#conta caracter so do primeiro nome
contaprimnome = len(nomeusuario.split()[0])

print('Certo! o seu nome maiúsculo é: {}, minusculo é: {} , ele tem {} caracteres e seu primeiro nome tem {} caracteres'.format(maiusc,minusc,contatiraespaco,contaprimnome))


