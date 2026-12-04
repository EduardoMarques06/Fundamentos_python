#autor: Eduardo Marques
#Projeto: Listas

#Listas de desejos
#               0        1      2      3
desejos = ['dinheiro','carro','ps5','viagem']

print(desejos)

#adicionar o item na lista
desejos.append('mac')
print(desejos)

#alterar contéudo de uma posição
#mudar o carro para BMW
desejos[1] = 'BMW'
print(desejos)

#deletar um item da lista
#excluir BMW
del desejos[1]
print(desejos)

#inserir um inovo desejo na posição 1
desejos.insert(1,'dodge')
print(desejos)

#ordenar a lista
desejos.sort()
print(desejos)