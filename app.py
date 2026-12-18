import streamlit as st 
from openai import OpenAI 

st.set_page_config(page_title="My Green AI", page_icon="\U0001F331")
st.title("\U0001F331 My Green AI")
st.caption("Powered by a fast, energy-efficient open-weight model.")

# Connect to Groq using your secret API key
client= OpenAI(
  base_url="https://api.groq.com/openai/v1",
  api_key=st.secrets["API_KEY"],
)

# Give your AI a personality (System Prompt)
SYSTEM_PROMPT ={
  "role": "system",
  "content": "You are a friendly, helpful AI assistant. Keep answers clear,accurate, and easy to understand."
}
# Start chat history
if "messages" not in st.session_state:
  st.session_state.messages = [SYSTEM_PROMPT]

# Display past messages (skip the hidden system prompt)
for msg in st.session_state.messages[1:]:
  with st.chat_message(msg["role"]):
    st.markdown(msg["content"])

# When the user sends a message
if prompt := st.chat_input("Ask me anything...."):
  st.session_state.messages.append({"role": "user", "content": prompt})
  with st.chat_message("user"):
    st.markdown(prompt)

response = client.chat.completions.create(
  model="openai/gpt-oss-20b",
  messages=st.session_state.messages,
)
reply = response.choices[0].message.content

with st.chat_message("assistant"):
    st.markdown(reply)
               
  st.session_state.messages.append({"role": "assistant",
                                    "content": reply
                                   })
