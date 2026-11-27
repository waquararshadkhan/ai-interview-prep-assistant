import os
import time

import streamlit as st
from google.genai import errors

from rag import Retriever, answer, load_chunks, make_client

st.set_page_config(page_title="Interview-Prep Assistant", page_icon="📘")
st.title("📘 DSA & SQL Interview-Prep Assistant")
st.caption("Answers come only from my study notes, with the source shown. If the notes don't cover it, it says so.")


@st.cache_resource
def get_retriever() -> Retriever:
    return Retriever(load_chunks())


def get_api_key() -> str | None:
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.environ.get("GEMINI_API_KEY")


retriever = get_retriever()
api_key = get_api_key()

with st.sidebar:
    st.subheader("Topics in my notes")
    for title in sorted({c.id.split("#")[0].replace("_", " ").title() for c in retriever.chunks}):
        st.write("•", title)
    st.caption(f"{len(retriever.chunks)} note sections indexed")
    st.divider()
    st.write("Try asking:")
    st.write("- When should I use a sliding window?")
    st.write("- Difference between WHERE and HAVING?")
    st.write("- How does binary search work?")

if not api_key:
    st.error("No GEMINI_API_KEY found. Add it in Streamlit secrets (or as an environment variable) to enable answers.")
    st.stop()

client = make_client(api_key)

if "history" not in st.session_state:
    st.session_state.history = []

for turn in st.session_state.history:
    with st.chat_message(turn["role"]):
        st.markdown(turn["content"])

question = st.chat_input("Ask a DSA or SQL interview question")
if question:
    st.session_state.history.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching my notes..."):
            start = time.time()
            try:
                result = answer(client, retriever, question)
            except errors.ClientError as e:
                if e.code == 429:
                    st.error("The free API limit was reached. Please try again in a minute.")
                elif e.code in (400, 401, 403):
                    st.error("The API key was rejected. Check GEMINI_API_KEY in Streamlit secrets.")
                else:
                    st.error(f"The AI service returned an error ({e.code}). Please try again.")
                st.stop()
            except errors.ServerError:
                st.error("The AI service is busy. Please try again in a moment.")
                st.stop()
            except Exception:
                st.error("Couldn't reach the AI service. Please try again.")
                st.stop()
        st.markdown(result["answer"])
        if result["sources"]:
            with st.expander("Retrieved note sections"):
                for cid, title, score in result["sources"]:
                    st.write(f"`{cid}` - {title} (similarity {score})")
        st.caption(f"{time.time() - start:.1f}s")
    st.session_state.history.append({"role": "assistant", "content": result["answer"]})
