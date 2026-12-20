import streamlit as st
import numpy as np

st.set_page_config(
    page_title="Imposto de Renda",
    layout="centered"
)


st.title("💰 Calculadora de Imposto de Renda")
st.markdown("Calcule seu Imposto de forma pratica e rápida, informe seu salário e veja o valor do imposto a ser pago.")
st.markdown("""
- Até R$ 2.428,80: Isento
- De R$ 2.428,81 até R$ 2.826,82: 7,5%
- De R$ 2.826,83 até R$ 3.751,05: 15%
- De R$ 3.751,06 até R$ 4.664,68: 22,5%
- Acima de R$ 4.664,68: 27,5%
""")

a=st.number_input("Informe seu salário: ",)
if st.button("Calcular"):

    if a < 2428.80:
        st.write("Você está isento do Imposto de Renda");
    elif a >2428.81 and a < 2826.82:
        resultado = (a/100*7.5);
        st.write(f"Seu imposto é de R$ {resultado:.2f}");
    elif a > 2826.82 and a < 3751.05:
        resultado = (a/100*15);
        st.write(f"Seu imposto é de R$ {resultado:.2f}");
    elif a > 3751.05 and a < 4664.68:
        resultado = (a/100*22.5);
        st.write(f"Seu imposto é de R$ {resultado:.2f}");
    else:
        resultado = (a/100*27.5);
        st.write(f"Seu imposto é de R$ {resultado:.2f}");  

