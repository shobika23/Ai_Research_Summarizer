import streamlit as st
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# -----------------------------
# Load Models (Cached)
# -----------------------------
@st.cache_resource
def load_models():
    embed_model = SentenceTransformer("all-MiniLM-L6-v2")
    tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
    model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")
    return embed_model, tokenizer, model

embed_model, tokenizer, model = load_models()

# -----------------------------
# Load FAISS + Chunks
# -----------------------------
@st.cache_resource
def load_data():
    index = faiss.read_index("faiss_index.index")
    chunks = np.load("chunks.npy", allow_pickle=True)
    files = np.load("files.npy", allow_pickle=True)
    return index, chunks, files

index, chunks, files = load_data()

# -----------------------------
# UI
# -----------------------------

st.title("📚 AI Research Paper Summarizer and Insight Extractor")

query = st.text_input("Ask Questions About Your Research Papers:")

if query:

    # Embed Query
    query_vector = embed_model.encode([query])
    query_vector = np.array(query_vector).astype("float32")

    # Search Top 3
    k = 3
    distances, indices = index.search(query_vector, k)

    # Convert distance → confidence
    confidence = 1 / (1 + distances[0][0])

    threshold = 0.4   # Confidence threshold

    # Reject if confidence too low
    if confidence < threshold:
        st.error("❌ No relevant information found in research papers.")
        st.write("🔎 Confidence Score:", round(confidence, 3))
    else:
        # Combine top chunks
        context = ""
        for i in range(k):
            context += chunks[indices[0][i]] + "\n"

        prompt = f"""
You are a research assistant.

Based strictly on the context below, answer the question in a single clear paragraph.
Explain what specific problem the proposed model addresses.
Do not list phrases.
Do not repeat words.
Write in complete sentences.

Context:
{context}

Question:
{query}
"""

        inputs = tokenizer(prompt, return_tensors="pt", truncation=True)

        outputs = model.generate(
            **inputs,
            max_length=150,
            min_length=60,
            temperature=0.3,
            do_sample=False,
            repetition_penalty=2.5,
            no_repeat_ngram_size=4
        )

        answer = tokenizer.decode(outputs[0], skip_special_tokens=True)

        # Display Answer
        st.subheader("🧠 Answer:")
        st.write(answer)

        # Display Confidence
        st.subheader("🔎 Confidence Score:")
        st.write(round(confidence, 3))