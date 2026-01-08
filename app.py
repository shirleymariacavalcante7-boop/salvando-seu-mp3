import streamlit as st
from gtts import gTTS
import io

# Configuração da página
st.set_page_config(page_title="Salvando seu MP3", page_icon="🔊")

def gerar_site():
    st.title("🔊 Salvando seu MP3")
    st.subheader("Transforme seus textos em áudio de forma simples e rápida!")

    # Área de entrada de texto
    texto = st.text_area("Digite o texto que você quer converter:", 
                         placeholder="Ex: Você sabe como chamar a atenção de um trouxa?...",
                         height=200)

    # Nome do arquivo e idioma
    col1, col2 = st.columns(2)
    with col1:
        nome_arquivo = st.text_input("Nome do arquivo (sem extensão):", value="meu_audio")
    with col2:
        idioma = st.selectbox("Escolha o idioma:", ["Português", "Inglês", "Espanhol"], index=0)
    
    # Mapeamento de idiomas para a gTTS
    mapa_idiomas = {"Português": "pt", "Inglês": "en", "Espanhol": "es"}

    if st.button("Gerar Áudio"):
        if texto.strip() == "":
            st.error("Por favor, digite algum texto antes de converter!")
        else:
            try:
                with st.spinner('Processando áudio...'):
                    # Gerar o áudio na memória (buffer) em vez de salvar no disco do servidor
                    tts = gTTS(text=texto, lang=mapa_idiomas[idioma], slow=False)
                    fp = io.BytesIO()
                    tts.write_to_fp(fp)
                    fp.seek(0)

                    # Mostrar player de áudio para teste
                    st.audio(fp, format='audio/mp3')

                    # Botão de download
                    st.download_button(
                        label="📥 Baixar MP3",
                        data=fp,
                        file_name=f"{nome_arquivo}.mp3",
                        mime="audio/mp3"
                    )
                    st.success(f"Áudio '{nome_arquivo}.mp3' pronto para download!")
            except Exception as e:
                st.error(f"Erro ao gerar áudio: {e}")

if __name__ == "__main__":
    gerar_site()