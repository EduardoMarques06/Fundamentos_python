#autor: Eduardo Marques
#projeto: loop while - tabuada
import streamlit as st
tabuada  = st.number_input("Digite a tabuada desejada")
i = 1
if st.button("Calcular tabuada"):
    while i <= 10:
        st.success(f'{tabuada:.0f} X {i} = {tabuada * i}')
        i = i + 1

