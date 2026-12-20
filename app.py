
import re
import streamlit as st
from chatbot import get_response


# ================= PAGE CONFIGURATION =================

st.set_page_config(
    page_title="CODSOFT AI Chatbot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)


# ================= CUSTOM CSS =================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #101426, #1b2140);
    color: #ffffff;
}

/* Main content width */
.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Header */
.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 800;
    color: #a78bfa;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #b8bfd8;
    font-size: 15px;
    margin-bottom: 30px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #252d49;
    border: 1px solid #343d60;
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 12px;
}

/* Chat input */
.stTextInput input {
    background-color: #252d49 !important;
    color: white !important;
    border: 1px solid #555b80 !important;
    border-radius: 10px !important;
    padding: 12px !important;
}

.stTextInput input:focus {
    border: 1px solid #a78bfa !important;
    box-shadow: 0 0 5px #8b5cf6 !important;
}

/* Buttons */
.stButton button {
    background-color: #8b5cf6;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    width: 100%;
    transition: 0.2s;
}

.stButton button:hover {
    background-color: #7c3aed;
    color: white;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #151b30;
}

/* Footer */
.footer {
    text-align: center;
    color: #8d95ad;
    font-size: 13px;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# ================= SESSION STATE =================

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! 👋 Welcome to CODSOFT Bot. "
                "I'm your rule-based virtual assistant. "
                "What's your name?"
            )
        }
    ]

if "user_name" not in st.session_state:
    st.session_state.user_name = None


# ================= SIDEBAR =================

with st.sidebar:

    st.markdown("## 🤖 CODSOFT Bot")

    st.caption("Your AI conversation assistant")

    st.divider()

    st.markdown("### 💡 What can I answer?")

    st.markdown("""
    - General conversation
    - Personal questions
    - Python and programming
    - Artificial Intelligence
    - Machine Learning
    - Deep Learning and NLP
    - Science and technology
    - Jokes, stories and fun facts
    - Basic calculations
    - Unit conversion
    """)

    st.divider()

    if st.session_state.user_name:
        st.success(f"Hello, {st.session_state.user_name}!")

    else:
        st.info("Tell the chatbot your name to personalize the conversation.")

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello again! 👋 What's your name?"
            }
        ]
        st.session_state.user_name = None
        st.rerun()

    st.divider()

    st.caption("CODSOFT AI Internship | Task 1")


# ================= HEADER =================

st.markdown(
    '<div class="main-title">🤖 CODSOFT AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your simple rule-based virtual assistant</div>',
    unsafe_allow_html=True
)


# ================= SUGGESTED QUESTIONS =================

with st.expander("✨ Explore suggested questions"):

    suggestions = [
        "How are you?",
        "What is Artificial Intelligence?",
        "Explain Machine Learning",
        "What is Python?",
        "Tell me a joke",
        "What is a neural network?",
        "What is 25 + 35?",
        "Tell me a fun fact"
    ]

    for question in suggestions:
        if st.button(question, key=f"suggest_{question}"):
            st.session_state.pending_question = question
            st.rerun()


# ================= DISPLAY CHAT HISTORY =================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ================= MESSAGE PROCESSING =================

def process_message(user_text):

    user_text = user_text.strip()

    if not user_text:
        return

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_text
        }
    )

    # Detect name introduction
    name_match = re.match(
        r"^(?:my name is|i am|i'm|call me)\s+([a-zA-Z]+)$",
        user_text,
        re.IGNORECASE
    )

    if name_match:

        st.session_state.user_name = (
            name_match.group(1).capitalize()
        )

        bot_response = (
            f"Nice to meet you, {st.session_state.user_name}! 😊 "
            "I'll remember your name during this session."
        )

    else:

        bot_response = get_response(
            user_text,
            st.session_state.user_name
        )

    # Save chatbot response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": bot_response
        }
    )


# ================= HANDLE SUGGESTED QUESTION =================

if "pending_question" in st.session_state:

    question = st.session_state.pop("pending_question")

    process_message(question)

    st.rerun()


# ================= USER INPUT =================

def send_message():

    user_text = st.session_state.user_input

    process_message(user_text)

    st.session_state.user_input = ""


st.text_input(
    "Message",
    placeholder="Type your message here...",
    key="user_input",
    on_change=send_message,
    label_visibility="collapsed"
)

st.caption("Press Enter to send your message.")


# ================= FOOTER =================

st.divider()

st.markdown(
    """
    <div class="footer">
        Developed by Tanishq Bhorpe<br>
        CODSOFT Artificial Intelligence Internship 2026
    </div>
    """,
    unsafe_allow_html=True
)
