import streamlit as st

from services.chat_utilities import get_answer
from services.get_models_list import get_ollama_models_list
from services.get_title import get_chat_title

from db.conversations import (
    create_new_conversation,
    add_message,
    get_all_conversations,
    get_conversation,
)


# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="My ChatGPT",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 My ChatGPT")


# ============================================================
# Model Selection
# ============================================================

if "OLLAMA_MODELS" not in st.session_state:
    st.session_state["OLLAMA_MODELS"] = get_ollama_models_list()

models = st.session_state["OLLAMA_MODELS"]

if not models:
    st.error("❌ No Ollama models found. Please make sure Ollama is running.")
    st.stop()

selected_model = st.selectbox(
    "🧠 Select Model",
    models,
)


# ============================================================
# Session State
# ============================================================

st.session_state.setdefault(
    "conversation_id",
    None,
)

st.session_state.setdefault(
    "conversation_title",
    None,
)

st.session_state.setdefault(
    "chat_history",
    [],
)


# ============================================================
# Sidebar
# ============================================================

with st.sidebar:

    st.header("💬 My ChatGPT")

    # New Conversation
    if st.button(
        "➕ New Conversation",
        use_container_width=True,
    ):
        st.session_state.conversation_id = None
        st.session_state.conversation_title = None
        st.session_state.chat_history = []

        st.rerun()

    st.divider()

    st.subheader("🗂️ Conversations")

    conversations = get_all_conversations()

    if not conversations:
        st.caption("No conversations yet.")

    for cid, title in conversations.items():

        is_current = (
            cid == st.session_state.conversation_id
        )

        if is_current:
            label = f"🟢 {title}"
        else:
            label = f"💬 {title}"

        if st.button(
            label,
            key=f"conversation_{cid}",
            use_container_width=True,
        ):

            doc = get_conversation(cid)

            if doc:

                st.session_state.conversation_id = cid

                st.session_state.conversation_title = (
                    doc.get(
                        "title",
                        "Untitled Conversation",
                    )
                )

                st.session_state.chat_history = [
                    {
                        "role": message["role"],
                        "content": message["content"],
                    }
                    for message in doc.get(
                        "messages",
                        [],
                    )
                ]

            st.rerun()


# ============================================================
# Current Conversation Title
# ============================================================

if st.session_state.conversation_title:

    st.caption(
        f"💬 {st.session_state.conversation_title}"
    )


# ============================================================
# Display Chat History
# ============================================================

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(
            message["content"]
        )


# ============================================================
# Chat Input
# ============================================================

user_query = st.chat_input(
    "💭 Ask AI something..."
)


if user_query:

    # --------------------------------------------------------
    # 1. Show User Message
    # --------------------------------------------------------

    with st.chat_message("user"):
        st.markdown(user_query)

    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": user_query,
        }
    )


    # --------------------------------------------------------
    # 2. Create / Update Conversation
    # --------------------------------------------------------

    if st.session_state.conversation_id is None:

        try:

            title = get_chat_title(
                selected_model,
                user_query,
            ) or "New Conversation"

        except Exception:

            title = "New Conversation"


        conversation_id = create_new_conversation(
            title=title,
            role="user",
            content=user_query,
        )

        st.session_state.conversation_id = (
            conversation_id
        )

        st.session_state.conversation_title = (
            title
        )

    else:

        add_message(
            st.session_state.conversation_id,
            "user",
            user_query,
        )


    # --------------------------------------------------------
    # 3. Get Assistant Response
    # --------------------------------------------------------

    try:

        assistant_text = get_answer(
            selected_model,
            st.session_state.chat_history,
        )

    except Exception as e:

        assistant_text = (
            f"⚠️ Error getting response: {e}"
        )


    # --------------------------------------------------------
    # 4. Show Assistant Response
    # --------------------------------------------------------

    with st.chat_message("assistant"):

        st.markdown(
            assistant_text
        )

    st.session_state.chat_history.append(
        {
            "role": "assistant",
            "content": assistant_text,
        }
    )


    # --------------------------------------------------------
    # 5. Persist Assistant Message
    # --------------------------------------------------------

    if st.session_state.conversation_id:

        add_message(
            st.session_state.conversation_id,
            "assistant",
            assistant_text,
        )
