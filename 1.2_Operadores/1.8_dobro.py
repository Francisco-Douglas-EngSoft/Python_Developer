'''Faça um programa que leia um número Inteiro e mostre na tela o seu dobro, triplo e raiz quadrada.'''

num = int(input('Digite um número Inteiro: '))
dobro = num * 2
triplo = num * 3
raiz = num ** (1/2)
print('O dobro de {} é {}, o triplo é {} e a raiz quadrada é {:.2f}'.format(num, dobro, triplo, raiz))