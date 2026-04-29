from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
import streamlit as st

chat = ChatOllama(model="llama3.2")

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a helpful assistant")
    ]

def chat_response(user_input):
    st.session_state.messages.append(HumanMessage(content=user_input))
    response = chat.invoke(st.session_state.messages)
    st.session_state.messages.append(AIMessage(content=response.content))
    return response.content

st.set_page_config(page_title="My AI Chatbot")
st.header("My AI Chatbot 🤖")

with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("You: ")
    submit = st.form_submit_button("Send")

if submit and user_input:
    response = chat_response(user_input)
    st.subheader("Answer:")
    st.write(response)