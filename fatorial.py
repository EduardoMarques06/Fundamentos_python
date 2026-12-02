#autor: Eduardo Marques
#projeto: fatorial com loop while

#fatorial = int(input("Digite o fatorial desejado: "))
#i = fatorial
#while i > 0:
    #i = i - 1
    #fatorial = fatorial * i
    #print(f"{fatorial}")

import streamlit as st

st.title("Calculadora de fatorial")
fatorial = st.number_input("digite o fatorial desejado")
i = fatorial - 1



if st.button("Calcular o fatorial"):
    
    while i > 0:
       
        fatorial = fatorial * i
        i = i - 1

st.success(f"o fatorial é {fatorial}")
        




    

