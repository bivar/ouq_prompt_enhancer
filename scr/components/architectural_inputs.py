import streamlit as st
from components.filters import select_with_other

def render_architectural_inputs():
    # --- ÁREA PRINCIPAL: Inputs Técnicos ---
    st.header("📝 Parâmetros de Arquitetura")
    st.markdown("Preencha as características e o estilo do seu projeto para gerar um prompt otimizado.")

    col1, col2 = st.columns(2)

    with col1:
        horario_clima = select_with_other("⛅ Horário / Clima (Time/Weather)", 
                                    ["Golden Hour", "Blue Hour", "Dia Nublado (difusa)", "Noite Estrelada", "Pós-chuva (reflexos)"], "horario")
        nivel_detalhe = select_with_other("🔍 Nível de Detalhe", 
                                    ["Hyper-realistic", "Raw Photo", "Editorial de Arquitetura", "Maquete Volumétrica"], "detalhe")
        materiais = select_with_other("🧱 Materiais de Destaque", 
                                ["Concreto ripado", "Madeira carbonizada (Shou Sugi Ban)", "Vidro canelado", "Corten"], "materiais")
        camera = select_with_other("📸 Lente / Câmera (Lens/Camera)",
                            ["Lente 50mm", "Grande Angular 14mm", "Teleobjetiva 200mm", "Lente Macro 35mm", "Drone DJI", "Câmera Analógica 35mm"], 
                            "camera",
                            multiselect=False)

    with col2:
        vegetacao = select_with_other("🌿 Vegetação (Landscape)", 
                                ["Tropical", "Temperada", "Desértica", "Jardim Vertical", "Sem vegetação"], "vegetacao")
        presenca_humana = select_with_other("🚶 Presença Humana", 
                                    ["Sem pessoas (vazio)", "Silhuetas desfocadas", "Lifestyle familiar"], "humanos")
        angulo = select_with_other("📐 Ângulo / Perspectiva (Angle)", 
                            ["Eye-level (Nível do olho)", "Vista Aérea (Bird's-eye view)", "Worm's-eye view (De baixo para cima)", "Perspectiva Isométrica", "Frontal Simétrica", "Ponto de Fuga Central"], 
                            "angulo",
                            multiselect=False)

    sujeito_principal = st.text_area("🏠 Descrição Base do Projeto (Obrigatório)", 
                                    placeholder="Ex: Pavilhão minimalista japonês de um andar com telhado plano...")
    texto_embutido = st.text_input("🔡 Texto na Imagem (Opcional)", 
                                placeholder="Ex: Sinalização 'MUSEU' em letras iluminadas")
    return sujeito_principal, texto_embutido, horario_clima, nivel_detalhe, materiais, camera, vegetacao, presenca_humana, angulo