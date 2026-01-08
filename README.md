🔍 VectorXplore

VectorXplore is a semantic search and recommendation web application that retrieves information based on meaning, not keywords.
It uses Hugging Face sentence embeddings, a FAISS vector database, and a Streamlit UI to provide an interactive and modern AI-powered search experience.

🚀 Demo Features

🔍 Meaning-based (semantic) search

🧠 AI embeddings using Hugging Face models

🗄️ Vector database (FAISS) for fast similarity search

🎨 Clean and interactive Streamlit UI

🧹 Clear database button

⚡ Session-safe (no data loss on interaction)

🧠 How It Works

User adds text documents through the UI

Each document is converted into a vector embedding

Embeddings are stored in a vector database

User enters a search query

The system retrieves the most semantically similar documents

Unlike keyword search, VectorXplore understands context and meaning.

🏗️ System Architecture
User Input
   ↓
Sentence Embedding Model
   ↓
Vector Database (FAISS)
   ↓
Similarity Search
   ↓
Relevant Results

🛠️ Tech Stack

Python

Streamlit – UI framework

FAISS – Vector database

Sentence Transformers

Hugging Face – Pretrained embedding models

NumPy

📁 Project Structure
vectorxplore/
│
├── app.py          # Main Streamlit application
├── requirements.txt
└── README.md

▶️ How to Run Locally
1️⃣ Install Dependencies
pip install -r requirements.txt

2️⃣ Run the App
streamlit run app.py


The app will open automatically in your browser.

🧪 How to Use
➕ Add Documents

Use the sidebar to add documents one by one, for example:

Machine learning is a subset of artificial intelligence.

Deep learning uses neural networks.

Vector databases store embeddings.

Click “Add to Database” after each document.

🔎 Search

Enter a meaningful query such as:

How do machines learn?


The app will return the most relevant documents based on semantic similarity.

🧹 Clear Database

Use the “Clear Database” button in the sidebar to reset the vector store and start fresh.

💡 Real-World Use Cases

Semantic document search

Resume ↔ Job matching

Recommendation systems

Enterprise knowledge bases

Foundation for RAG & AI chatbots

🎯 Why This Project Is Valuable

Demonstrates modern AI search systems

Uses tools applied in real production environments

Goes beyond basic ML models

Strong foundation for RAG and LLM applications

Excellent portfolio & interview project

🧠 Interview-Ready Summary

VectorXplore is a semantic search application that uses Hugging Face embeddings and a FAISS vector database to retrieve context-aware results through a Streamlit interface.

🚀 Future Enhancements

PDF / document upload

Persistent storage (save vectors to disk)

Similarity score visualization

Deployment on Hugging Face Spaces

RAG-based question answering

❤️ Acknowledgements

Hugging Face

FAISS

Streamlit