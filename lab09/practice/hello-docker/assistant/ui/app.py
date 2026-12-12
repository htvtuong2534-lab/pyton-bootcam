
import uuid

import streamlit as st

from ui.api_client import APIClient, ChatResult
from ui.logic import format_sources, status_note

st.set_page_config(
    page_title="Study Assistant",
    page_icon="🎓",
    layout="centered"
)

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

if "rated" not in st.session_state:
    st.session_state.rated = set()


client = APIClient()

if not client.healthy():
    st.error("Cannot reach the assistant. Is the backend running?")

st.title("Study Assistant")


with st.sidebar:
    st.header("Sample questions")

    sample_questions = [
        "How much is tuition for 18 credits?",
        "Can I register my thesis with 118 credits?",
        "What is the graduation process?"
    ]

    for question in sample_questions:
        if st.button(question):
            st.session_state.pending_question = question

    st.divider()
    st.caption(
        "AI-generated answers may not always be accurate. "
        "Please check official documents."
    )


# Hiển thị lịch sử chat
for i, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

        if msg["role"] == "assistant":

            sources_text = format_sources(msg.get("sources", []))
            if sources_text:
                st.caption(sources_text)

            note = status_note(
                ChatResult(
                    ok=True,
                    escalate=msg.get("escalate", False),
                    degraded=msg.get("degraded", False)
                )
            )

            if note:
                st.info(note)

            # Feedback buttons
            rid = msg.get("request_id")

            if rid:
                if rid not in st.session_state.rated:
                    c1, c2 = st.columns(2)

                    if c1.button("👍", key=f"up_{i}"):
                        client.send_feedback(rid, 1)
                        st.session_state.rated.add(rid)
                        st.toast("Thanks for your feedback!")
                        st.rerun()

                    if c2.button("👎", key=f"down_{i}"):
                        client.send_feedback(rid, -1)
                        st.session_state.rated.add(rid)
                        st.toast("Thanks – we will look at this answer.")
                        st.rerun()
                else:
                    st.caption("Thanks for your feedback!")


# Nhận câu hỏi từ người dùng
prompt = st.chat_input("Ask your question...")

# Nếu người dùng chọn câu hỏi mẫu ở sidebar
if "pending_question" in st.session_state:
    prompt = st.session_state.pop("pending_question")


# Nếu có câu hỏi thì gửi đến backend
if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            result = client.ask(
                prompt,
                st.session_state.session_id
            )

        if result.ok:
            answer = result.answer
            st.markdown(answer)

            sources_text = format_sources(result.sources)
            if sources_text:
                st.caption(sources_text)

            note = status_note(result)
            if note:
                st.info(note)

            # Feedback buttons for the new answer
            rid = result.request_id

            if rid and rid not in st.session_state.rated:
                c1, c2 = st.columns(2)

                if c1.button("👍", key=f"up_new_{rid}"):
                    client.send_feedback(rid, 1)
                    st.session_state.rated.add(rid)
                    st.toast("Thanks for your feedback!")
                    st.rerun()

                if c2.button("👎", key=f"down_new_{rid}"):
                    client.send_feedback(rid, -1)
                    st.session_state.rated.add(rid)
                    st.toast("Thanks – we will look at this answer.")
                    st.rerun()

        else:
            answer = result.error
            st.error(answer)

    # Lưu câu trả lời vào lịch sử
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": result.sources,
        "escalate": result.escalate,
        "degraded": result.degraded,
        "request_id": result.request_id
    })
