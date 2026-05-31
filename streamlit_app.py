import streamlit as st
from app import get_response

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Chatbot")
st.caption("A simple NLP-powered chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("Settings")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:

    # Show user message immediately
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    response, confidence = get_response(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": f"{response}\n\nConfidence: {confidence:.2%}" }
    )

    st.rerun()