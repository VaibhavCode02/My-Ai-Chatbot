import streamlit as st
import openai
from openai.types.chat import ChatCompletionMessageParam

# --- 1. App Configuration ---
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 My AI Assistant")
st.set_page_config(layout="wide")

# Use your Groq or OpenAI key here
# Best practice: Use st.secrets or environment variables
API_KEY = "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" 

client = openai.OpenAI(
    base_url="https://api.groq.com/openai/v1", # Remove this if using OpenAI
    api_key=API_KEY
)

# --- 2. Initialize Session State ---
# Streamlit re-runs the whole script on every interaction, 
# so we use 'session_state' to keep the chat history alive.
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful, witty assistant."}
    ]

# --- 3. Display Chat History ---
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# --- 4. User Input & AI Response ---
if prompt := st.chat_input("What is on your mind?"):
    # Add user message to state and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=st.session_state.messages
            )
            full_response = response.choices[0].message.content
            st.markdown(full_response)
            
            # Add assistant response to state
            st.session_state.messages.append({"role": "assistant", "content": full_response})
        except Exception as e:
            st.error(f"Error: {e}")