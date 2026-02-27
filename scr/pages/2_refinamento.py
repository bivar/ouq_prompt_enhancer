import streamlit as st
import os
import sys

# Adiciona o diretório pai (scr) ao PATH para que o Python (e o Linter do VS Code) encontrem a pasta 'utils'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.gemini_api import GeminiAPI
from components.architectural_inputs import render_architectural_inputs

# Configuração da página Streamlit (Opcional por já estar no app.py, mas útil para acesso direto)
st.set_page_config(page_title="OUQ Studio - Refinamento", page_icon="✨", layout="wide")

# Cliente da API do HF
gemini_client = GeminiAPI()

# Interface do App
st.title("✨ Nano Banana Architect - Refinamento")
st.markdown("Gerador de prompts descritivos e fisicamente precisos (PBR) para visualização arquitetônica com IAs generativas.")

# --- ÁREA PRINCIPAL: Inputs Técnicos ---
(sujeito_principal, texto_embutido, horario_clima, 
nivel_detalhe, materiais, camera, vegetacao, 
presenca_humana, angulo) = render_architectural_inputs()

# --- BOTÃO E PROCESSAMENTO ---
if st.button("🚀 Gerar Prompt Otimizado", type="primary"):
    if not sujeito_principal.strip():
        st.warning("⚠️ Por favor, preencha a Descrição Base do Projeto.")
    else:
        # Carregar System Prompt
        mode = "MODE: Refinement Mode"
        system_prompt = gemini_client.load_system_prompt()
        
        if system_prompt:
            # Monstar input formatado do usuário
            user_input_parts = [
                f"Subject: {sujeito_principal}",
                f"Time/Weather: {horario_clima}",
                f"Detail Level: {nivel_detalhe}",
                f"Materials: {materiais}",
                f"Vegetation: {vegetacao}",
                f"Human Presence: {presenca_humana}",
                f"Camera/Lens: {camera}",
                f"Angle/Perspective: {angulo}"
            ]
            
            if texto_embutido.strip():
                user_input_parts.append(f"Text to incorporate: {texto_embutido}")
                
            final_user_input = "\n".join(user_input_parts)
            final_user_input = mode + "\n" + final_user_input
            
            with st.spinner(f"O agente está processando usando {st.secrets['model']['LLM_MODEL']}..."):
                resultado = gemini_client.generate_prompt(final_user_input)
                
                if resultado:
                    st.success("✅ Prompt gerado com sucesso!")
                    st.markdown("### 📋 Resultado Output")
                    # Renderizamos diretamente na aplicação.
                    if "```" not in resultado:
                        st.code(resultado, language="markdown")
                    else:
                        st.markdown(resultado)
