#Autor: Eduardo Marques
#projeto : imc

 #streamlit
import streamlit as st

 #titulo
st.title("Calculadora de IMC")
 #entrada de dados
peso = st.number_input("Digite seu peso")
altura = st.number_input("Digite sua altura")
 #botão
if st.button("Calcular IMC"):
    imc = peso / (altura ** 2)
    
    st.success(f"seu imc é  {imc:.2f}")

    if imc < 18.5:
        st.warning("baixo do peso normal")
    elif imc <= 24.9:
        st.success("peso normal")
    elif imc <= 29.9:
        st.warning("acima do peso")
    elif imc <= 34.9:
        st.warning("obesidade grau 1")
    elif imc <= 39.9:
        st.warning("obesidade grau 2")
    else:
        st.error("obesidade grau 3")
