
import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS Styling
st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #0E1117;
    color: #FFFFFF;
}

/* Main heading */
h1 {
    color: #FFFFFF;
    font-size: 38px !important;
    font-weight: 700 !important;
}

/* Description text */
p {
    color: #B8C0CC;
}

/* Chat input */
.stChatInput textarea {
    background-color: #202633 !important;
    color: white !important;
    border-radius: 12px !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #151B26;
}

/* Buttons */
.stButton button {
    background-color: #6558E8;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 8px 18px;
}

/* Button hover */
.stButton button:hover {
    background-color: #8075FF;
    color: white;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #1B2330;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

</style>
""", unsafe_allow_html=True)

# Connect to Gemini API
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# Application title
st.title("🤖 Gemini AI Chatbot")
st.write("Welcome! Ask me anything.")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Type your message here...")

if prompt:
    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Gemini response
    with st.chat_message("assistant"):
        with st.spinner("Gemini is thinking..."):
            try:
                conversation = []

                for message in st.session_state.messages:
                    role = "user" if message["role"] == "user" else "model"
                    conversation.append({
                        "role": role,
                        "parts": [{"text": message["content"]}]
                    })

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=conversation
                )

                answer = response.text
                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
