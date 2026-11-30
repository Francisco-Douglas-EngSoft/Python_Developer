'''Aprimore o desafio anterior, mostrando no final:
A) A soma de todos os valores pares digitados.
B) A soma dos valores da terceira coluna.
C) O maior valor da segunda linha.'''

matriz = []
tamanho = int(input('Tamanho da Matriz: '))

for linha in range(tamanho):
    valores_linha = []
    
    for coluna in range(tamanho):
        valor = int(input(f'Digite o valor para a posição {coluna}: '))
        valores_linha.append(valor)
        
    matriz.append(valores_linha)
    
print('-'*35)
for linha in matriz:
    for valor in linha:
        print(f'{valor:5}', end='')
    print('')
    
print('-'*35)


soma = 0
maior = 0
for linha in range(0, tamanho):
    soma += matriz(linha)[2]
print(f'A soma dos Valores da Terceira Coluna é {soma}')

for coluna in range(0, tamanho):
    if coluna == 0:
        maior = matriz[1][coluna]
    elif matriz[1][coluna] > maior:
        maior = matriz[1][coluna]
print(f'O Maior valor da Segunda Linha e {maior}')