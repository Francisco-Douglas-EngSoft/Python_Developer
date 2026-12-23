# Exemplos de operadores lógicos

tem_idade = True
tem_autorizacao = False

print('E (and):', tem_idade and tem_autorizacao)
print('OU (or):', tem_idade or tem_autorizacao)
print('NÃO (not):', not tem_idade)

# Operadores lógicos também podem ser usados em expressões relacionais
idade = 18
print('Pode entrar?', idade >= 18 and tem_autorizacao)
