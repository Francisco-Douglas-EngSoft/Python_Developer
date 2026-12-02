'''Crie um programa que leia nome, sexo e idade de várias pessoas, 
guardando os dados de cada pessoa em um dicionário e todos os dicionários 
em uma lista. No final, mostre: 
A) Quantas pessoas foram cadastradas 
B) A média de idade 
C) Uma lista com as mulheres 
D) Uma lista de pessoas com idade acima da média'''

total = 0
somaIdades = 0
listaMulheres = []
acimaMedia = []

while True:
    pessoa = {}
    pessoa['nome'] = input('Nome: ')
    pessoa['sexo'] = input('Sexo [M/F]: ').strip().upper()[0]
    
    while pessoa['sexo'] not in 'MF':
        print('ERRO! Por favor, digite apenas M ou F.')
        
    pessoa['idade'] = int(input('Idade:'))
    somaIdades += pessoa['idade']
    total += 1
    
    if pessoa['sexo'] == 'F':
        listaMulheres.append(pessoa['nome'])

    resp = input('Quer continuar? [S/N] ').strip().upper()[0]
    if resp == 'N':
        break

mediaIdade = somaIdades / total

for p in range(0, total):
    if pessoa['idade'] > mediaIdade:
        acimaMedia.append(pessoa['nome'])

print(f'A) Ao todo temos {total} pessoas cadastradas.')
print(f'B) A média de idade é de {mediaIdade:.2f} anos.')
print(f'C) As mulheres cadastradas foram: {", ".join(listaMulheres)}')
print(f'D) Lista das pessoas que estão acima da média: {", ".join(acimaMedia)}')
            