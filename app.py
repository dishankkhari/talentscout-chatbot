import streamlit as st
from llm_agent import run_agent_with_stream
import base64
import logging


def img_to_base64(image_path):
    """Convert image to base64."""
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except Exception as e:
        logging.error(f"Error converting image to base64: {str(e)}")
        return None
    
# --- UI Setup with custom styles and sidebar ---
st.set_page_config(page_title="TalentScout Hiring Assistant", page_icon="👨‍💼")

st.markdown(
        """
        <style>
        .cover-glow {
            width: 90%;
            height: auto;
            padding: 3px;
            box-shadow: 
                0 0 5px #330000,
                0 0 10px #660000,
                0 0 15px #990000,
                0 0 20px #CC0000,
                0 0 25px #FF0000,
                0 0 30px #FF3333,
                0 0 35px #FF6666;
            position: relative;
            z-index: -1;
            border-radius: 40px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
with st.sidebar:
    st.title("TalentScout Assistant")

    # Load and display sidebar image
img_path = "C:\\Users\\245642\\Desktop\\talent scout\\talentscout-chatbot\\—Pngtree—hr department human resources manager_13126912.png"
img_base64 = img_to_base64(img_path)
if img_base64:
    st.sidebar.markdown(
        f'<img src="data:image/png;base64,{img_base64}" class="cover-glow">',
        unsafe_allow_html=True,
    )








    
    st.sidebar.markdown("""
        ### Basic Interactions
        - **Ask About Streamlit**: Type your questions about Streamlit's latest updates, features, or issues.
        - **Search for Code**: Use keywords like 'code example', 'syntax', or 'how-to' to get relevant code snippets.
        - **Navigate Updates**: Switch to 'Updates' mode to browse the latest Streamlit updates in detail.
        """)

# Add sidebar content

    

st.title("TalentScout Hiring Assistant")

# --- Initialize Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []
    # Initial greeting message from the chatbot
    with st.chat_message("assistant"):
        st.write("Hello! I am TalentScout's Hiring Assistant. Let's begin your screening. What is your full name?")

# --- Display Conversation History ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- Chat Input ---
user_input = st.chat_input("Type your response here...")
if user_input:
    # Append user message to the conversation history
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Prepare chat history for the agent
    chat_history = []
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_history.append(("human", msg["content"]))
        else:
            chat_history.append(("assistant", msg["content"]))

    # Call the agent and stream the response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        for text in run_agent_with_stream(user_input, chat_history):
            full_response += text
            response_placeholder.markdown(full_response + "▌")
        response_placeholder.markdown(full_response)
    
    # Append the agent's full response to the conversation history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
