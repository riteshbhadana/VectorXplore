import faiss
import streamlit as st

DIM = 384

def init_db():
    if "index" not in st.session_state:
        st.session_state.index = faiss.IndexFlatL2(DIM)
        st.session_state.documents = []

def add_docs(vectors, docs):
    init_db()
    st.session_state.index.add(vectors)
    st.session_state.documents.extend(docs)

def search(query_vector, k=5):
    init_db()

    if st.session_state.index.ntotal == 0:
        return []

    k = min(k, st.session_state.index.ntotal)
    _, idx = st.session_state.index.search(query_vector, k)

    return [
        st.session_state.documents[i]
        for i in idx[0]
        if i != -1 and i < len(st.session_state.documents)
    ]
