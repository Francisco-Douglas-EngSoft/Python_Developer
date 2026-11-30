'''Faça um programa que ajude um jogador da MEGA SENA a criar palpites.
O programa vai perguntar quantos jogos serão gerados e vai sortear 6 
números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta.'''
from random import randint as rand

lista = list()
jogos = list()
cont = 0
quant = int(input('Quantos jogos vocer quer Sortear: '))
tot = 1

while tot <= quant:
    cont = 0
    while True:
        num = rand(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
print(f'Os Numeros Sorteados foram {jogos}')

for i, l in enumerate(jogos):
    print(f'Jogo: {i+1}: {l}')