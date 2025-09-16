#crie um programa que leia um nome de uma cidade e diga se ela começa ou nao com o nome santo

cidade = str(input('Digite o nome da sua cidade:')).strip()

confere = cidade[:5].upper() == 'SANTO'

print(confere)