'''Crie um programa que leia nome e duas notas de vários 
alunos e guarde tudo em uma lista composta. No final, 
mostre um boletim contendo a média de cada um e permita
que o usuário possa mostrar as notas de cada aluno individualmente.'''

ficha = list()

while True:
    nome = str(input('Nome do aluno: '))
    nota1 = float(input('Primeira nota: '))
    nota2 = float(input('Segunda nota: '))
    media = (nota1 + nota2) / 2
    ficha.append([nome, [nota1, nota2], media])
    resp = str(input('Quer continuar [S/N]: ')).upper()
    
    if resp == "N":
        break
    
print('-='*30)
print(f'{"No.":<4}{"Nome":<10}{"Media":>8}')
print('-'*30)

for i, a in enumerate(ficha):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')