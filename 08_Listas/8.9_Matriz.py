'''Crie um programa que declare uma matriz de dimensão 
3×3 e preencha com valores lidos pelo teclado. 
No final, mostre a matriz na tela, com a formatação correta.'''

matriz = []
tamanho = int(input('Digite o tamanho da Matriz: '))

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