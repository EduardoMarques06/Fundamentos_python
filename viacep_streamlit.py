#autor: Eduardo Marques
#Projeto : Uso de dicionario no consumo e API

#Requisição HTTP - GET
import requests
import streamlit as st

#Input de dados no CEP
st.title("Busca cep")

cep = st.number_input('Digite seu CEP(somente números):')
#Acesso a URL
if st.button("buscar"):
    url = f'https://viacep.com.br/ws/{cep:.0f}/json/'
    resposta = requests.get(url)
    dados = resposta.json()
#Print
   

    st.success(f"Rua: {dados['logradouro']}")
    st.success(f"Bairro: {dados['bairro']}")
    st.success(f"Cidade: {dados['localidade']}")
    st.success(f"UF: {dados['uf']}")



