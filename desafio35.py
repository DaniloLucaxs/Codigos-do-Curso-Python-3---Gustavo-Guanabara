

#cada valor desses inseridos em cada variavel tem que ser menor do que a soma dos outros 2 valores

#faça um programa que leia 3 valores e diga se os valores podem montar um triangulo ou não.

a = float(input('digite o valor 1:'))
b = float(input('digite o valor 2:'))
c = float(input('digite o valor 3:'))


if a < b + c and b < a + c and c < a + b:
    print('Com esses valores você pode montar um triangulo!')

else:
    print('você não pode montar um triângulo!')