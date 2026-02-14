import streamlit as st
from chatbot_model import get_response

st.set_page_config(page_title="College Assistant Chatbot", page_icon="🎓")
st.title("🎓 AI College Assistant Chatbot")
st.markdown("Ask me anything about **college admissions, courses, placements, or facilities**!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"🧑 **You:** {msg['content']}")
    else:
        st.markdown(f"🤖 **Bot:** {msg['content']}")

user_input = st.text_input("Type your question here...")

if st.button("Send"):
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        bot_reply = get_response(user_input)
        st.session_state.messages.append({"role": "bot", "content": bot_reply})
        st.rerun()
