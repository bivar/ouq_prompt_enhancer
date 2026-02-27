import streamlit as st
import json
import os

st.set_page_config(page_title="OUQ Studio - Architect App", page_icon="🏗️", layout="wide")

# Define pages with custom titles and icons for the sidebar
home_page = st.Page("app.py", title="Home", icon="🏠")
refinamento_page = st.Page("pages/2_refinamento.py", title="Refinamento", icon="✨")
planta_page = st.Page("pages/1_geracao_planta.py", title="Geração de 3D a partir de Planta Baixa", icon="📐")

# Register pages for navigation
st.navigation([home_page, refinamento_page, planta_page])

def login_screen():
    st.title("🏗️ OUQ Studio - Hub de Arquitetura")
    st.markdown("Por favor, faça login com sua conta Google para acessar o sistema.")
    st.button("Log in with Google", on_click=st.login)

def load_allowed_users():
    try:
        return st.secrets["allowed_users"]["users"]
    except Exception:
        return []

def main():
    # Checa login
    if not st.user.get("is_logged_in"):
        login_screen()
        st.stop()

    # Dados do usuário
    user_email = st.user.get("email")
    user_name  = st.user.get("name", "Usuário")
    user_pic   = st.user.get("picture")

    # Checa permissão
    allowed_users = load_allowed_users()
    if allowed_users and user_email not in allowed_users:
        st.error(f"⚠️ Acesso negado. O e-mail `{user_email}` não tem permissão.")
        st.markdown("Se você acha que isso é um erro, contate o administrador.")
        st.button("Log out", on_click=st.logout)
        st.stop()

    # Sidebar
    if user_pic:
        st.sidebar.image(user_pic, width=100)
    st.sidebar.write(f"Olá, {user_name}!")
    st.sidebar.button("Sair (Logout)", on_click=st.logout)

    # Conteúdo principal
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

main()