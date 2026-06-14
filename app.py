import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Learning Assistant")

st.title("🤖 AI Learning Assistant")

api_key = st.sidebar.text_input(
    "Groq API Key",
    type="password"
)

if not api_key:
    st.info("Masukkan Groq API Key di sidebar.")
    st.stop()

client = Groq(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ketik pertanyaan Anda")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):

        try:

            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            answer = completion.choices[0].message.content

            st.write(answer)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        except Exception as e:
            st.error(str(e))