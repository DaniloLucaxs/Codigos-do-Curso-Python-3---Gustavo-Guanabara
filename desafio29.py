velocidade = float(input('você está em que velocidade?'))


padrao = 80

multa = (velocidade - padrao)*7  


if velocidade <= padrao:
    print('você está liberado!')

else:
    print('você foi multado, deve pagar {} reais!'.format(multa))