'''Crie um programa que leia nome, ano de nascimento e carteira de trabalho 
e cadastre-o (com idade) em um dicionário. Se por acaso a CTPS for diferente 
de ZERO, o dicionário receberá também o ano de contratação e o salário. 
Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar.'''

nome = str(input('Nome: '))
ano_nascimento = int(input('Ano de nascimento: '))
carteira_trabalho = int(input('Carteira de trabalho (0 não tem): '))
idade = 2026 - ano_nascimento

pessoa = {
    'nome': nome,
    'idade': idade,
    'carteira_trabalho': carteira_trabalho
}
if carteira_trabalho != 0:
    ano_contratacao = int(input('Ano de contratação: '))
    salario = float(input('Salário: R$ '))
    aposentadoria = (ano_contratacao + 35) - ano_nascimento
    pessoa['ano_contratacao'] = ano_contratacao
    pessoa['salario'] = salario
    pessoa['aposentadoria'] = aposentadoria
else:
    pessoa['aposentadoria'] = 'Não aplicável'