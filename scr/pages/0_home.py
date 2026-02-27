import streamlit as st

st.title("🏗️ OUQ Studio - Hub de Arquitetura")
st.markdown("Bem-vindo ao OUQ Studio Prompt Enhancer. Selecione a ferramenta desejada abaixo.")
st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("📐 Geração de Imagem: Planta Baixa")
    st.markdown("Gere imagens arquitetônicas realistas a partir de plantas baixas e esboços.")
    if st.button("Acessar Ferramenta de Geração", type="primary", use_container_width=True):
        st.switch_page("pages/1_geracao_planta.py")

with col2:
    st.header("✨ Refinamento de Imagem: Prompts")
    st.markdown("Gere prompts descritivos e fisicamente precisos (PBR) para refinar suas visualizações.")
    if st.button("Acessar Ferramenta de Refinamento", type="primary", use_container_width=True):
        st.switch_page("pages/2_refinamento.py")