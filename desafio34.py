#faça um sistema que pergunte o valor do salario, se ele ganha mais q 1250 é um aumento de 10%, se for menos o aumento é de 15%

salario = float(input('digite o seu salário:'))

if salario <= 1250:
    salarioatual = salario * 1.15
    print('seu salário com aumento de 15% ficou em {:.2f}R$ '.format(salarioatual))

else: salario > 1250
salariomaior = (salario * 1.10)
print('o seu salário atual é de: {:.2f}R$'.format(salariomaior))
    
