'''Faça um programa que leia nome e peso de várias pessoas,
guardando tudo em uma lista. No final, mostre:
A) Quantas pessoas foram cadastradas.
B) Uma listagem com as pessoas mais pesadas.
C) Uma listagem com as pessoas mais leves.'''

pessoas = []
continuar = 'S'

while continuar == 'S':
    nome = str(input('Nome da Pessoa: '))
    peso = float(input(f'Peso do(a) {nome}: '))
    pessoas.append([nome, peso])

    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()
    while continuar not in ('S', 'N'):
        continuar = str(input('Resposta invalida. Quer continuar? [S/N] ')).strip().upper()

maior_peso = max(pessoa[1] for pessoa in pessoas)
menor_peso = min(pessoa[1] for pessoa in pessoas)

maisPesadas = [pessoa[0] for pessoa in pessoas if pessoa[1] == maior_peso]
maisLeves = [pessoa[0] for pessoa in pessoas if pessoa[1] == menor_peso]

print(f'\nAo todo, voce cadastrou {len(pessoas)} pessoas.')
print(f'O maior peso foi de {maior_peso:.1f}kg. Peso de {maisPesadas}')
print(f'O menor peso foi de {menor_peso:.1f}kg. Peso de {maisLeves}')