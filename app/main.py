"""Interfaz de chat en Streamlit."""
import streamlit as st

from app.bedrock_client import BedrockChat
from app.config import get_settings
from app.prompts import SYSTEM_PROMPT

st.set_page_config(page_title="Asistente Cloud Computing", page_icon="☁️")
st.title("☁️ Asistente de Cloud Computing")
st.caption("Preparacion para AWS Cloud Practitioner")


@st.cache_resource
def get_chat() -> BedrockChat:
    return BedrockChat(get_settings(), SYSTEM_PROMPT)


if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    if st.button("Nueva conversacion"):
        st.session_state.messages = []
        st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Escribe tu pregunta..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Pensando..."):
                answer = get_chat().reply(st.session_state.messages)
        except Exception as exc:  # noqa: BLE001
            answer = f"Error al consultar Bedrock: {exc}"
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
