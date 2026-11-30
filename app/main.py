"""Interfaz de chat en Streamlit."""
import streamlit as st

from app.bedrock_client import BedrockChat
from app.chat_store import ChatStore
from app.config import get_settings
from app.prompts import SYSTEM_PROMPT

st.set_page_config(page_title="Asistente Cloud Computing", page_icon="☁️")
st.title("Asistente de Cloud Computing")
st.caption("Preparacion para AWS Cloud Practitioner")


@st.cache_resource
def get_chat() -> BedrockChat:
    return BedrockChat(get_settings(), SYSTEM_PROMPT)


@st.cache_resource
def get_chat_store() -> ChatStore:
    return ChatStore()


chat_store = get_chat_store()
chats = chat_store.list_chats()

if not chats:
    st.session_state.active_chat_id = chat_store.create_chat()
    chats = chat_store.list_chats()
elif st.session_state.get("active_chat_id") not in {chat["id"] for chat in chats}:
    st.session_state.active_chat_id = chats[0]["id"]

with st.sidebar:
    if st.button("Nueva conversacion", use_container_width=True):
        st.session_state.active_chat_id = chat_store.create_chat()
        st.rerun()

    st.subheader("Conversaciones")
    for chat in chats:
        button_type = (
            "primary"
            if chat["id"] == st.session_state.active_chat_id
            else "secondary"
        )
        if st.button(
            chat["title"],
            key=f"chat_{chat['id']}",
            type=button_type,
            use_container_width=True,
        ):
            st.session_state.active_chat_id = chat["id"]
            st.rerun()

messages = chat_store.get_messages(st.session_state.active_chat_id)

for msg in messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Escribe tu pregunta..."):
    chat_store.add_message(st.session_state.active_chat_id, "user", prompt)
    messages = chat_store.get_messages(st.session_state.active_chat_id)
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Pensando..."):
                answer = get_chat().reply(messages)
        except Exception as exc:  # noqa: BLE001
            answer = f"Error al consultar Bedrock: {exc}"
        st.markdown(answer)
    chat_store.add_message(st.session_state.active_chat_id, "assistant", answer)
