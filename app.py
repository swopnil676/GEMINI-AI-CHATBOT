import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ---------------- API KEY ----------------
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        st.error("Gemini API key not configured!")
        st.stop()
MODEL_NAME = "gemini-3.6-flash"

if not API_KEY:
    st.error("❌ GEMINI_API_KEY not found in .env file")
    st.stop()

# ---------------- GEMINI CLIENT ----------------
@st.cache_resource
def get_client():
    return genai.Client(api_key=API_KEY)

client = get_client()

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #0f1117 !important;
    color: #ffffff;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #171923 !important;
}

/* Main content background */
[data-testid="stMain"] {
    background-color: #0f1117 !important;
}

/* Bottom chat input area */
[data-testid="stBottom"] {
    background-color: #0f1117 !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    background-color: #1b1e2b !important;
    border: 1px solid #303344 !important;
    border-radius: 15px !important;
}

/* Main heading */
.main-title {
    font-size: 42px;
    font-weight: bold;
    text-align: center;
    background: linear-gradient(90deg, #7c5cff, #00d4ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #a0a4b8;
    margin-bottom: 25px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #1b1e2b;
    border: 1px solid #303344;
    border-radius: 15px;
    padding: 15px;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background-color: #7c5cff;
    color: white;
    border-radius: 10px;
    border: none;
}

.stButton > button:hover {
    background-color: #6245e0;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.title("🤖 Gemini AI")
    st.divider()

    if st.button("➕ New Chat"):
        st.session_state.messages = []
        st.rerun()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    if st.button("🚪 Exit Chatbot"):
        st.session_state.messages = []
        st.success("Chat ended. You can close this tab.")
        st.stop()

    st.divider()

    st.subheader("⚙️ Model Information")
    st.write("**Model:** Gemini Flash")
    st.write("**Provider:** Google AI")

    st.metric(
        "Total Messages",
        len(st.session_state.messages)
    )

    st.divider()
    st.caption("Built with Python & Streamlit")

# ---------------- MAIN HEADER ----------------
st.markdown(
    '<div class="main-title">🤖 Gemini AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your intelligent AI-powered assistant</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- WELCOME MESSAGE ----------------
if not st.session_state.messages:
    st.info("👋 Welcome! Ask me anything to start a conversation.")

# ---------------- DISPLAY CHAT HISTORY ----------------
for message in st.session_state.messages:

    avatar = "👤" if message["role"] == "user" else "🤖"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# ---------------- USER INPUT ----------------
prompt = st.chat_input("Ask Gemini anything...")

if prompt:

    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤖"):

        try:
            with st.spinner("Gemini is thinking..."):

                # Convert previous messages into Gemini format
                history = []

                for msg in st.session_state.messages:

                    role = (
                        "user"
                        if msg["role"] == "user"
                        else "model"
                    )

                    history.append(
                        types.Content(
                            role=role,
                            parts=[
                                types.Part(text=msg["content"])
                            ]
                        )
                    )

                # Add current user message
                history.append(
                    types.Content(
                        role="user",
                        parts=[types.Part(text=prompt)]
                    )
                )

                # Generate response
                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=history
                )

                answer = response.text or "No response received."

            st.markdown(answer)

            # Save conversation
            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as err:
            st.error(f"❌ Error: {err}")