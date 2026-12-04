import streamlit as st
import requests


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="BoxingIQ",
    page_icon="🥊",
    layout="wide"
)


# --------------------------------------------------
# API CONFIGURATION
# --------------------------------------------------

API_URL = "http://127.0.0.1:8000/ask"


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>

    .main {
        background-color: #f8f9fc;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1100px;
    }

    .title {
        font-size: 42px;
        font-weight: 800;
        color: #172554;
        text-align: center;
    }

    .subtitle {
        font-size: 17px;
        color: #64748b;
        text-align: center;
        margin-bottom: 30px;
    }

    .answer-box {
        background-color: #f1f5f9;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #2563eb;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🥊 BoxingIQ")

    st.markdown("---")

    st.subheader("About BoxingIQ")

    st.write(
        "An AI-powered knowledge assistant "
        "designed to answer questions about "
        "the USA Boxing National Rulebook."
    )

    st.markdown("---")

    st.subheader("Features")

    st.write("📘 Rulebook-based answers")
    st.write("🤖 Gemini AI integration")
    st.write("🔍 Semantic document search")
    st.write("📄 Page-level source references")

    st.markdown("---")

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.caption("BoxingIQ | Version 1.0.0")


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="title">🥊 BoxingIQ</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered Boxing Intelligence & Knowledge Assistant'
    '</div>',
    unsafe_allow_html=True
)


st.divider()


# --------------------------------------------------
# WELCOME MESSAGE
# --------------------------------------------------

if not st.session_state.messages:

    st.markdown("### Welcome to BoxingIQ!")

    st.write(
        "Ask questions about USA Boxing rules, "
        "competition requirements, equipment, "
        "and regulations."
    )

    st.markdown("#### Try asking:")

    example_questions = [
        "What equipment must a boxer wear?",
        "What are the rules regarding mouthpieces?",
        "Are beards permitted during competition?",
        "What are the requirements for hand wraps?"
    ]

    for question in example_questions:

        if st.button(question, use_container_width=True):

            st.session_state.pending_question = question
            st.rerun()


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("📄 View Sources"):

                for source in message["sources"]:

                    st.write(
                        f"**Page:** {source['page']}"
                    )

                    st.write(
                        f"**Document:** {source['source']}"
                    )

                    st.divider()


# --------------------------------------------------
# QUESTION INPUT
# --------------------------------------------------

question = st.chat_input(
    "Ask anything about USA Boxing rules..."
)

if "pending_question" in st.session_state:

    question = st.session_state.pending_question

    del st.session_state.pending_question


# --------------------------------------------------
# PROCESS QUESTION
# --------------------------------------------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("BoxingIQ is thinking..."):

            try:

                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]

                sources = result["sources"]

                st.markdown(answer)

                if sources:

                    with st.expander("📄 View Sources"):

                        for source in sources:

                            st.write(
                                f"**Page:** {source['page']}"
                            )

                            st.write(
                                f"**Document:** {source['source']}"
                            )

                            st.divider()

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.exceptions.ConnectionError:

                error_message = (
                    "Unable to connect to the BoxingIQ backend. "
                    "Please make sure FastAPI is running."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })

            except requests.exceptions.Timeout:

                error_message = (
                    "The request timed out. Please try again."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })

            except requests.exceptions.RequestException as error:

                error_message = (
                    f"API request failed: {error}"
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })

            except Exception as error:

                error_message = (
                    f"An unexpected error occurred: {error}"
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })