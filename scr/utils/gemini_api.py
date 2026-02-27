import streamlit as st
import google.genai as genai

class GeminiAPI:
    def __init__(self):
        self.api_key = st.secrets["api"]["OUQ_GEMINI_API_KEY"]
        self.client = genai.Client(api_key=self.api_key)
        self.system_instruction_path = "scr/system_instructions.md"

    def load_system_prompt(self):
        """Lê o system prompt do arquivo Markdown."""
        try:
            with open(self.system_instruction_path, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            st.error(f"Erro: O arquivo não foi encontrado no caminho {self.system_instruction_path}.")
            return ""
        except Exception as e:
            st.error(f"Erro ao ler as instruções do sistema: {e}")
            return ""

    def generate_prompt(self, user_input, model_name="gemini-2.5-flash"):
        """Gera o prompt usando a API do Gemini no tier gratuito."""
        try:
            # O modelo recomendado para tier gratuito e tarefas gerais de texto rápido é o gemini-2.5-flash
            response = self.client.models.generate_content(
                model=model_name,
                config=genai.types.GenerateContentConfig(
                    system_instruction=self.load_system_prompt(),
                    max_output_tokens=2048,
                    temperature=0.3
                ),
                contents=user_input
            )
            return response.text
        except Exception as e:
            return f"**Erro ao conectar com a API do Gemini:** {e}"
