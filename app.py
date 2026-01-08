import streamlit as st
import faiss
from sentence_transformers import SentenceTransformer
import numpy as np

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="VectorXplore",
    page_icon="🔍",
    layout="centered"
)

st.title("🔍 VectorXplore")
st.caption("Semantic Search using Hugging Face Embeddings + Vector Database")

# --------------------------------------------------
# Load Embedding Model (Cached)
# --------------------------------------------------
@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()
EMBED_DIM = 384

# --------------------------------------------------
# Initialize Session State
# --------------------------------------------------
def init_db():
    st.session_state.index = faiss.IndexFlatL2(EMBED_DIM)
    st.session_state.documents = []

if "index" not in st.session_state or "documents" not in st.session_state:
    init_db()

# --------------------------------------------------
# Sidebar: Add Documents
# --------------------------------------------------
st.sidebar.header("➕ Add Documents")

doc_text = st.sidebar.text_area(
    "Enter a document",
    height=150,
    placeholder="Example: Machine learning is a subset of artificial intelligence."
)

if st.sidebar.button("Add to Database"):
    if doc_text.strip() == "":
        st.sidebar.warning("Please enter some text.")
    else:
        vector = model.encode([doc_text])
        vector = np.array(vector).astype("float32")

        st.session_state.index.add(vector)
        st.session_state.documents.append(doc_text)

        st.sidebar.success("✅ Document added!")

st.sidebar.markdown("---")
st.sidebar.write(f"📦 **Documents stored:** {len(st.session_state.documents)}")

# 🔥 CLEAR DATABASE BUTTON
if st.sidebar.button("🧹 Clear Database"):
    init_db()
    st.sidebar.success("Database cleared successfully!")

# --------------------------------------------------
# Main: Search Section
# --------------------------------------------------
st.subheader("🔎 Semantic Search")

query = st.text_input(
    "Ask a meaningful question",
    placeholder="Example: How do machines learn?"
)

top_k = st.slider("Number of results", 1, 5, 3)

if st.button("Search"):
    if query.strip() == "":
        st.warning("Please enter a search query.")
    elif len(st.session_state.documents) == 0:
        st.warning("No documents found. Please add documents first.")
    else:
        query_vector = model.encode([query])
        query_vector = np.array(query_vector).astype("float32")

        k = min(top_k, st.session_state.index.ntotal)
        distances, indices = st.session_state.index.search(query_vector, k)

        st.subheader("📄 Results")

        for i, idx in enumerate(indices[0]):
            if idx < len(st.session_state.documents):
                st.markdown(f"**{i+1}.** {st.session_state.documents[idx]}")
                st.caption(f"Distance score: {distances[0][i]:.4f}")

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit, Hugging Face & FAISS")
