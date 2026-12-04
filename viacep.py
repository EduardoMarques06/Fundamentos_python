#autor: Eduardo Marques
#Projeto : Uso de dicionario no consumo e API

#Requisição HTTP - GET
import requests

#Input de dados no CEP
cep = input('Digite seu CEP(somente números):\n')
#Acesso a URL
url = f'https://viacep.com.br/ws/{cep}/json/'
resposta = requests.get(url)
dados = resposta.json()
#Print
print(f"Rua: {dados['logradouro']}")
print(f"Bairro: {dados['bairro']}")
print(f"Cidade: {dados['localidade']}")
print(f"UF: {dados['uf']}")