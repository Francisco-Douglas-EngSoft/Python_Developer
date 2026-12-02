'''Crie um programa onde 4 jogadores joguem um dado e tenham resultados 
aleatórios. Guarde esses resultados em um dicionário em Python. No final, 
coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.'''
from random import randint as rand
jogadores = []
for n in range(1, 5):
    jogador = {'nome': f'Jogador {n}', 'dado': rand(1, 6)}
    jogadores.append(jogador)
    
print('Valores sorteados:')
for jogador in jogadores:
    print(f'{jogador["nome"]} tirou {jogador["dado"]}')

# Ordenar os jogadores pelo valor do dado em ordem decrescente
jogadores.sort(key=lambda x: x['dado'], reverse=True)

print('\nRanking dos jogadores:')
for i, jogador in enumerate(jogadores, start=1):
    print(f'{i}º lugar: {jogador["nome"]} com {jogador["dado"]}')