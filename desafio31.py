viagem = float(input('digite quantos kms será a sua viagem:'))


if viagem <= 200:
  ate200km = viagem * 0.50
  print('viagem até 200 kms voce será cobrado em: {:.2f}R$ '.format(ate200km))

else:
  viagemlonga = (viagem * 0.45)
  print('sua viagem foi maior que 200km, você será cobrado em: {:.2f}R$'.format(viagemlonga))    