import streamlit as st
from config.settings import Settings
from jarvis.gemini_engine import GeminiEngine
from jarvis.prompt_controller import PromptController
from jarvis.memory import Memory
from jarvis.assistant import JarvisAssistant

st.set_page_config(page_title="JARVIS AI", page_icon="🤖")

st.title("🧠 JARVIS – Your Personal AI Assistant")

# Sidebar
role = st.sidebar.selectbox(
    "Select Assistant Role",
    ["Tutor", "Coder", "Mentor"]
)

if st.sidebar.button("🧹 Clear Memory"):
    Memory().clear()
    st.sidebar.success("Memory Cleared")

# Initialize core components
settings = Settings()
engine = GeminiEngine(settings.load_api_key())
memory = Memory()
prompt_controller = PromptController(role)
jarvis = JarvisAssistant(engine, prompt_controller, memory)

# Display chat history
history = memory.get_raw()
for h in history:
    with st.chat_message(h["role"]):
        st.write(h["message"])

# User input
user_input = st.chat_input("Ask JARVIS...")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)

    response = jarvis.respond(user_input)

    with st.chat_message("assistant"):
        st.write(response)
