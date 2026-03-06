import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load models once
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

# Load FAISS index and data
index = faiss.read_index("faiss_index.index")
chunks = np.load("chunks.npy", allow_pickle=True)
files = np.load("files.npy", allow_pickle=True)

def ask_question(query, k=3):
    query_vector = embed_model.encode([query])
    query_vector = np.array(query_vector).astype("float32")

    distances, indices = index.search(query_vector, k)

    threshold = 1.0

    if np.all(distances[0] > threshold):
        return "Sorry, I couldn’t find relevant information in your research papers.", []

    context = ""
    retrieved_chunks = []

    for i in range(k):
        chunk = chunks[indices[0][i]]
        context += chunk + "\n"
        retrieved_chunks.append(chunk)

    prompt = f"""
    Answer the question based only on the context below.

    Context:
    {context}

    Question:
    {query}

    Answer:
    """

    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)
    outputs = model.generate(**inputs, max_length=200)

    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return answer, retrieved_chunks