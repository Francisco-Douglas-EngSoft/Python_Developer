#Dicionarios
dados = dict()
dados2 = {}

dados = {"nome":"Pedro", 
         'idade':23,
         'sexo':"M"}
print(dados)

#Adicionando dados
dados['casado'] = True
print(dados)

#Remover DEL
#valores    .values()
#Chaves     .keys()
#Items      .items()

for k, v in dados.items():
    print(f'O {k} e {v}')

