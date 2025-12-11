import streamlit as st
import Chatbot as bot

st.set_page_config(page_title="PaivaBot", page_icon="🥶", layout="centered")

# Configuração inicial da página
st.title("🥶 PaivaBot")
st.caption("Projeto integrador de I.A Generativa e síntese de voz da Microsoft")

# Inicialização da memória (cache)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "Você é um professor assistente prestativo e concentrado, responda em português do Brasil."}
    ]

# Renderizar mensagens antigas
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# Área de interação por texto
prompt = st.chat_input("Digite qualquer dúvida para o PaivaBot...")

if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Consultando o cérebro da IA..."):
            resposta_chatbot = bot.obter_resposta_ia(st.session_state.messages)
            st.markdown(resposta_chatbot)
            bot.falar_texto(resposta_chatbot)

# Área de interação por voz
st.markdown("### 🎙️ Perguntar por voz")
if st.button("Falar agora"):
    pergunta_falada = bot.reconhecer_fala()
    if pergunta_falada:
        with st.chat_message("user"):
            st.markdown(pergunta_falada)
        st.session_state.messages.append({"role": "user", "content": pergunta_falada})

        with st.chat_message("assistant"):
            with st.spinner("Consultando o cérebro da IA..."):
                resposta_chatbot = bot.obter_resposta_ia(st.session_state.messages)
                st.markdown(resposta_chatbot)
                bot.falar_texto(resposta_chatbot)
