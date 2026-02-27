import streamlit as st

st.set_page_config(page_title="OUQ Studio - Architect App", page_icon="🏗️", layout="wide")

def login_screen():
    st.title("🏗️ OUQ Studio - Hub de Arquitetura")
    st.markdown("Por favor, faça login com sua conta Google para acessar o sistema.")
    st.button("Log in with Google", on_click=st.login)

def load_allowed_users():
    try:
        return st.secrets["allowed_users"]["users"]
    except Exception:
        return []

# Checa login antes de qualquer coisa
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

# Navegação — home agora é pages/0_home.py
pg = st.navigation([
    st.Page("pages/0_home.py", title="Home", icon="🏠"),
    st.Page("pages/1_geracao_planta.py", title="Geração de 3D a partir de Planta Baixa", icon="📐"),
    st.Page("pages/2_refinamento.py", title="Refinamento", icon="✨"),
])
pg.run()