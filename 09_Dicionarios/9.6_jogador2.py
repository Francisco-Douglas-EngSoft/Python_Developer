'''Crie um programa que gerencie o aproveitamento de um jogador de futebol. 
O programa vai ler o nome do jogador e quantas partidas ele jogou. 
Depois vai ler a quantidade de gols feitos em cada partida. No final, 
tudo isso será guardado em um dicionário, incluindo o total de gols feitos durante o campeonato.
Aprimore o desafio para que ele funcione com vários jogadores, incluindo um sistema de visualização 
de detalhes do aproveitamento de cada jogador.
'''

#Programa principal
jogador = {}

while True:
    jogador['nome'] = input('Nome do Jogador: ')
    partidas = int(input(f'Quantas partidas {jogador["nome"]} jogou? '))
    gols = []

    for c in range(0, partidas):
        gols.append(int(input(f'Quantos gols na partida {c + 1}? ')))
    jogador['gols'] = gols
    jogador['total'] = sum(gols)
    print('-=' * 30)
    print(jogador)
    
    resp = input('Quer continuar? [S/N] ').strip().upper()[0]
    if resp == 'N':
        break

jogador['nome'] = input('Nome do Jogador: ')
partidas = int(input(f'Quantas partidas {jogador["nome"]} jogou? '))
gols = []

for c in range(0, partidas):
    gols.append(int(input(f'Quantos gols na partida {c + 1}? ')))
jogador['gols'] = gols
jogador['total'] = sum(gols)
print('-=' * 30)
print(jogador)