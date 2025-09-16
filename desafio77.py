# contando e mostrando vogais com tupla

guarda = ('aprender','programar','python','futuro','trabalhar','curso',)

for p in guarda:
    print(f'\n na palavras {p} temos: ', end=' ') 
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end=' ')
