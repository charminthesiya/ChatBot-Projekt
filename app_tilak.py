import streamlit as st
import time

# --- Setup Page Configuration ---
st.set_page_config(page_title="Chatbot Web App", page_icon="💬")

st.title("💬 Chatbot Web Interface")
st.caption("Base chat page implementation for User Story #34")

# --- State Management ---
# Store chat history so it persists between interactions
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- UI Element: Display Chat History ---
# Loop through the history and display messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- UI Element: User Input & Interaction ---
# acceptance criteria: "allows a user to type a message, send it"
if prompt := st.chat_input("Type your message here..."):
    
    # 1. Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # 2. Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 3. Generate Response (Mock logic for the base page)
    # acceptance criteria: "view the app's response"
    response_text = f"Received: {prompt} (Backend logic goes here)"
    
    # 4. Display assistant response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        # Simulate typing effect
        full_response = ""
        for chunk in response_text.split():
            full_response += chunk + " "
            time.sleep(0.05)
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    
    # 5. Add assistant response to state
    st.session_state.messages.append({"role": "assistant", "content": full_response})