#autor: Eduardo Marques
#Projeto : moeda api

import requests

url = f'https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL'
resposta = requests.get(url)
dados = resposta.json()

Dolar_dig =  float(input("digite o valor do dolar: "))
euro_dig =  float(input("digite o valor do dolar: "))
bitcoin_dig =  float(input("digite o valor do dolar: "))



variavel_dolar = dados['USDBRL']['bid']
variavel_euro = dados['EURBRL']['bid']
variavel_bitcoin = dados['BTCBRL']['bid']

print(f"Cotação do Dólar: {variavel_dolar}")
print(f"Cotação do Euro: {variavel_euro}")
print(f"Cotação do Bitcoin: {variavel_bitcoin}")

print(f"Dolar convertido: {variavel_dolar * Dolar_dig}")
print(f"Euro convertido: {variavel_euro * euro_dig}")
print(f"Bitcoin convertido: {variavel_bitcoin * bitcoin_dig}")