n1 = float(input('digite sua nota 1:'))
n2 = float(input('digite sua nota 2:'))

media = (n1 + n2) / 2

if media < 5.0:
    print('sua média foi {:.1f} você está reprovado!'.format(media))

elif media >= 5.0 and media <= 6.9:
    print('você está de recuperação! suaa média foi {:.1f}'.format(media))

else: 
    print('voce foi bigodi, passou! com média {:.1f} ! '.format(media))    


