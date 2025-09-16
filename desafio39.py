
nascimento = int(input('Digite o ano em que nasceu:'))

prazo = nascimento - 2007

passouprazo = 2007 - nascimento

idade = 2025 - nascimento



if nascimento > 2007:
    print('você ainda irá se alistar, tem {} anos falta {} Anos'.format(idade,prazo))


elif nascimento == 2007 or nascimento == 2006:
    print('está na hora de você se alistar! você tem {} anos'.format(idade))

else: 
    print('já passou do tempo de alistamento! você tem {} anos e passaram-se {} Anos'.format(idade,passouprazo))    