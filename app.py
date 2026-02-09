import streamlit as st
import requests
import io
from PIL import Image

# Configuração da página para parecer um app mobile
st.set_page_config(page_title="AI Wallpaper Gen", page_icon="🖼️", layout="centered")

# Estilização Customizada
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #ff4b4b; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎨 AI Wallpaper Maker")
st.caption("Transforme ideias em fundos de tela épicos em segundos.")

# Interface de usuário
prompt = st.text_input("Descreva o seu wallpaper:", placeholder="Ex: Cyberpunk city, neon lights, 8k, cinematic...")
aspect_ratio = st.selectbox("Formato:", ["9:16 (Celular)", "16:9 (Desktop)", "1:1 (Square)"])
style = st.selectbox("Estilo:", ["Realista", "Anime", "Cyberpunk", "Minimalista", "Óleo sobre tela"])

if st.button("Gerar Wallpaper ✨"):
    if prompt:
        with st.spinner("A IA está pintando sua obra-prima..."):
            try:
                # Aqui conectaríamos com a API (Ex: Stability AI ou OpenAI)
                # Para este exemplo, usaremos um placeholder que simula a resposta
                # Substitua pela sua lógica de API real
                
                # Exemplo de chamada (fictícia para demonstração):
                # response = requests.post("https://api.openai.com/v1/images/generations", ...)
                
                st.success("Imagem gerada com sucesso!")
                
                # Placeholder de imagem (substituir pela imagem da API)
                st.image("https://picsum.photos/400/700", caption="Seu novo Wallpaper", use_column_width=True)
                
                # Botão de Download
                st.download_button(label="Baixar Wallpaper", data="...", file_name="wallpaper.png", mime="image/png")
                
            except Exception as e:
                st.error(f"Erro ao gerar: {e}")
    else:
        st.warning("Por favor, digite uma descrição!")
