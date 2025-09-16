tabela = []


for _ in range(5):
   num = (int(input('Digite um número:')))
   if not tabela or num > tabela [-1]:
      tabela.append(num)
   else:
      pos = 0
      while pos < len(tabela):
         if num <= tabela[pos]:
            tabela.insert(pos,num)
            break
         pos += 1


print(f' Lista de forma ordenada: {tabela}')   


