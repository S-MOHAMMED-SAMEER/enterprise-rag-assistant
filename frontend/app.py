import streamlit as st
import requests
import time

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Enterprise GenAI Assistant",
    page_icon="🤖",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_pdf" not in st.session_state:
    st.session_state.last_pdf = None

st.markdown("""
<style>
header {visibility:hidden;}

.block-container{
    padding-top:1rem;
    max-width:900px;
}

.stApp{
    background:#f5f7fb;
}

.chat-user{
    background:white;
    padding:18px;
    border-radius:12px;
    border:1px solid #ddd;
    margin-bottom:10px;
    font-size:20px;
    line-height:1.7;
}

.chat-ai{
    background:white;
    padding:18px;
    border-radius:12px;
    border:1px solid #ddd;
    margin-bottom:20px;
    font-size:20px;
    line-height:1.7;
}

.title{
    text-align:center;
    font-size:40px;
    font-weight:800;
}

.subtitle{
    text-align:center;
    color:gray;
    margin-bottom:30px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="title">🤖 Enterprise GenAI Assistant</div>
<div class="subtitle">Enterprise Retrieval-Augmented Generation Assistant</div>
""", unsafe_allow_html=True)

with st.sidebar:

    st.title("🤖 Enterprise AI")

    if st.session_state.logged_in:
        menu = st.radio("Navigation", ["Document Chat", "Logout"])
    else:
        menu = st.radio("Navigation", ["Login", "Signup"])

if menu == "Signup":

    st.subheader("Create Account")

    username = st.text_input("Username")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Signup"):

        response = requests.post(
            f"{BACKEND_URL}/signup",
            params={
                "username": username,
                "email": email,
                "password": password
            }
        )

        st.success(response.json().get("message", ""))

elif menu == "Login":

    st.subheader("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        response = requests.post(
            f"{BACKEND_URL}/login",
            params={
                "email": email,
                "password": password
            }
        )

        data = response.json()

        if "access_token" in data:

            st.session_state.logged_in = True
            st.success("Login Successful ✅")
            time.sleep(1)
            st.rerun()

        else:
            st.error(data.get("message", "Login Failed"))

elif menu == "Document Chat":

    st.markdown("### 📄 Current PDF")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        if st.session_state.last_pdf != uploaded_file.name:

            with st.spinner("Processing PDF..."):

                files = {"file": uploaded_file}

                response = requests.post(
                    f"{BACKEND_URL}/upload-pdf",
                    files=files
                )

                data = response.json()

                if response.status_code == 200:

                    st.session_state.last_pdf = uploaded_file.name

                    st.success(
                        f"✅ {uploaded_file.name} uploaded"
                    )

                    st.info(
                        f"Chunks Created: {data['total_chunks']}"
                    )

                else:
                    st.error(data)

    if st.session_state.last_pdf:

        st.success(
            f"Using PDF: {st.session_state.last_pdf}"
        )

    st.divider()

    for message in st.session_state.messages:

        if message["role"] == "user":

            st.markdown(
                f'<div class="chat-user">🧑 {message["content"]}</div>',
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f'<div class="chat-ai">🤖 {message["content"]}</div>',
                unsafe_allow_html=True
            )

    question = st.chat_input(
        "Ask questions about your PDF..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        try:

            response = requests.post(
                f"{BACKEND_URL}/ask",
                params={"question": question}
            )

            data = response.json()

            answer = data.get(
                "answer",
                "No answer returned."
            )

            answer = answer.replace(
                "NetGuard AI EntityExtract",
                "- NetGuard AI\n- EntityExtract"
            )

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:

            st.session_state.messages.append({
                "role": "assistant",
                "content": str(e)
            })

        st.rerun()

elif menu == "Logout":

    st.session_state.logged_in = False
    st.session_state.messages = []
    st.session_state.last_pdf = None

    st.success("Logged Out")

    time.sleep(1)
    st.rerun()
