import streamlit as st
import rag

st.title("Ask the rulebook")
st.caption(f"Runs on this laptop with {rag.MODEL}. Your questions are not sent to any cloud service.")
method = st.sidebar.radio("Search method", ["bm25", "hybrid"])
q = st.text_input("Your question", placeholder="What is the minimum attendance to sit for exams?")
if q:
    with st.spinner("Reading the rules..."):
        text, hits, secs = rag.answer(q, method)
    st.markdown(text)
    st.caption(f"{secs:.1f} seconds")
    st.subheader("Passages used")
    for page, passage in hits:
        with st.expander(f"PDF page {page}"):
            st.write(passage)
