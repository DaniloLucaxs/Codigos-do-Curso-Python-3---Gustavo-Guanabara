from datetime import date



#explicando o codigo, 1° vc precisa criar uma variavel atribuindo 0 para ela ser seu contador
# 2° você deixa o input dentro do laço for pra repetir quantas vzs precisar. 
# 3° você faz a soma tanto no if e tanto no else e se tiver mais possibilidades. 
# 4° você mostra os dados com um print fora do laço.
# 5° Lembrete, nunca esqueça dos laços. condições sempre dentro. 

print('Sistema que lê nascimento de 7 pessoas e mostra quantas pessoas são maiores d idade e quantas ainda não são')
maiores = 0
menores = 0
for c in range (0,  7):
   nascimento = int(input('Digite o ano do seu Nascimento:'))
   idade = date.today().year - nascimento
   if idade >=21:
    maiores += 1    
   else:
    menores += 1

print('Contabilizando tivemos {} Pessoas Maiores e {} Pessoas menores.'.format(maiores, menores)) 
 

 #FIZ IGUAL O GUANABARA, MATEI A NOTA!