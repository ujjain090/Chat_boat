import streamlit as st
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()


@st.cache_resource
def load_model():
    return init_chat_model("gemini-2.5-flash", model_provider="google_genai")


model = load_model()


def get_streamed_response(prompt: str):
    full_response = ""
    for chunk in model.stream(prompt):
        full_response += chunk.content
        yield full_response


st.title("Chat with Gemini LLM")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    conversation = []
    for msg in st.session_state.messages:
        role = "Human" if msg["role"] == "user" else "Assistant"
        conversation.append(f"{role}: {msg['content']}")
    full_prompt = "\n".join(conversation)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        for response in get_streamed_response(full_prompt):
            message_placeholder.markdown(response + "▌")
        message_placeholder.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
