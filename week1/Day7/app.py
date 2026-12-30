
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load Gemini API key from Day4 .env
env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# App title
st.title("🤖 My Gemini AI Chatbot")
st.caption("Ask questions and learn with AI.")

# Check API key
if not api_key:
    st.error("Gemini API key not found. Check your Day4 .env file.")
    st.stop()

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("Chat Settings")
    st.write("Your conversation is stored during this session.")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Get Gemini response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                conversation = [
                    {
                        "role": "user" if msg["role"] == "user" else "model",
                        "parts": [{"text": msg["content"]}]
                    }
                    for msg in st.session_state.messages
                ]

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=conversation
                )

                answer = response.text or "No response received."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")
