#minha lógica!!!
#print('sistema pra ver se Frase é um Palindromo ou não ')

#frases = str(input('Digite uma frase:')).upper()

#fsemespaco = frases.replace(' ', '')
#inverte = fsemespaco[::-1]


#if fsemespaco == inverte:
 #   print('a sua frase é um palindromo!')

#else:
#    print('sua frase não é um palindromo!')
   
#print('sua frase ao inverso é: {}'.format(inverte))



#Lógica com For!!

frase = str(input('Digite uma frase:'))
palavra = frase.split()
junto = ''.join(palavra)
inverso = ''
for letra in range (len(junto)- 1, -1, -1):
   inverso += junto[letra]
if inverso == junto:
  print('Temos um palíndromo')

else:
  print('Não temos um palíndromo')
