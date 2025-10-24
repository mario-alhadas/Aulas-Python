
import streamlit as st
from PIL import Image

st.set_page_config(page_title="Jogo do Bondinho", page_icon="🚡", layout="centered")

st.markdown("<h1 style='text-align: center; color: #2E8B57;'>Jogo do Bondinho</h1>", unsafe_allow_html=True)

st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Cable_car_icon.svg/1024px-Cable_car_icon.svg.png", width=150)

st.markdown("""
<p style='text-align: center; color: #4682B4;'>
O bondinho está em manutenção e agora só pode levar <strong>30 pessoas</strong> por viagem.<br>
Já temos <strong>8 professores</strong> confirmados. Será que todos os alunos e monitores cabem?
</p>
""", unsafe_allow_html=True)

numero_alunos = st.number_input("Digite a quantidade de alunos:", min_value=0, step=1)
numero_monitores = st.number_input("Digite a quantidade de monitores:", min_value=0, step=1)

if st.button("Verificar viagem"):
    professores = 8
    capacidade = 30
    total = numero_alunos + numero_monitores + professores

    if total <= capacidade:
        st.success("🎉 Pode ir! Todos cabem no bondinho em uma única viagem.")
    else:
        st.error("🚫 Não pode ir! O bondinho não tem capacidade suficiente. Será necessário dividir em mais viagens.")
