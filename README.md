# AI-Powered Research Paper Summarizer and Insight Extractor

## 📖 Overview

The **AI-Powered Research Paper Summarizer and Insight Extractor** is an intelligent application designed to help researchers, students, and professionals quickly understand research papers. It uses Natural Language Processing (NLP), Retrieval-Augmented Generation (RAG), semantic search, and Knowledge Graphs to generate summaries, extract key insights, and answer user queries based on uploaded research papers.

Instead of reading lengthy research articles manually, users can upload papers and receive concise summaries along with important information such as objectives, methodologies, datasets, results, and future work.

---

## 🚀 Features

* Upload research papers for analysis
* Generate AI-powered summaries
* Extract key insights from research papers
* Semantic search using vector embeddings
* Interactive question answering using a RAG pipeline
* Knowledge Graph visualization with Neo4j
* Simple and interactive Streamlit interface

---

## 🛠️ Tech Stack

### Programming Language

* Python

### Libraries & Frameworks

* Streamlit
* Sentence Transformers (`all-MiniLM-L6-v2`)
* Transformers (FLAN-T5)
* FAISS
* Pandas
* OpenPyXL

### Database

* Neo4j (Knowledge Graph)

### AI & NLP Technologies

* Natural Language Processing (NLP)
* Retrieval-Augmented Generation (RAG)
* Sentence Embeddings
* Semantic Search
* Knowledge Graph

---

## 📂 Project Workflow

1. Upload one or more research papers.
2. Extract text from the documents.
3. Generate embeddings using Sentence Transformers.
4. Store embeddings in a FAISS vector index.
5. Retrieve the most relevant content based on the user's question.
6. Generate concise summaries and answers using FLAN-T5.
7. Extract important research insights.
8. Store relationships in Neo4j for Knowledge Graph visualization.

---

## 📁 Project Structure

```text
AI-Research-Paper-Summarizer/
│
├── app.py
├── requirements.txt
├── papers/
├── embeddings/
├── faiss_index/
├── knowledge_graph/
├── triples.json
├── utils/
├── models/
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/AI-Research-Paper-Summarizer.git
```

### Move into the Project Folder

```bash
cd AI-Research-Paper-Summarizer
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 💡 How It Works

* The user uploads research papers.
* The application extracts text from the documents.
* Sentence Transformers convert the text into vector embeddings.
* FAISS performs semantic similarity search.
* The RAG pipeline retrieves the most relevant content.
* FLAN-T5 generates summaries and answers user questions.
* Neo4j stores relationships between concepts for visualization as a Knowledge Graph.

---

## 🎯 Applications

* Academic research
* Literature review
* Student learning
* Research paper exploration
* Knowledge discovery
* Scientific document analysis

---

## 🔮 Future Enhancements

* Support for multiple document formats
* Multi-language research paper summarization
* Citation and reference extraction
* Automatic keyword generation
* Research paper recommendation system
* Interactive knowledge graph visualization
* PDF annotation and highlighting
* Cloud deployment

---

## 📸 Screenshots

Add screenshots of:

* Home Page
* Research Paper Upload
* Generated Summary
* Question Answering Interface
* Knowledge Graph Visualization

---

## 🤝 Contributing

Contributions are welcome. Feel free to fork the repository, create a new branch, and submit a pull request with improvements or bug fixes.

---

## 📄 License

This project is intended for educational and research purposes. You may modify and use it according to your requirements.

---

## 👩‍💻 Author

**Shobika M**

AI & Data Science Student

Passionate about Artificial Intelligence, Machine Learning, NLP, and Full Stack Development.
