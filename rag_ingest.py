import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model
# Make sure you have downloaded all-MiniLM-L6-v2 offline if needed
model = SentenceTransformer("all-MiniLM-L6-v2")

texts = []
file_names = []

# Folder containing research papers (current folder)
DATA_FOLDER = "."

# Loop through files
for file in os.listdir(DATA_FOLDER):
    if file.endswith("_FullText.txt"):
        with open(os.path.join(DATA_FOLDER, file), "r", encoding="utf-8") as f:
            content = f.read()
            
            # Fixed-size chunking
            chunk_size = 500  # characters per chunk
            chunks = [content[i:i+chunk_size] for i in range(0, len(content), chunk_size)]
            
            # Keep only chunks with meaningful text
            for chunk in chunks:
                chunk = chunk.strip()
                if len(chunk) > 50:  # ignore very small chunks
                    texts.append(chunk)
                    file_names.append(file)

print(f"✅ Total chunks collected: {len(texts)}")

# Create embeddings
embeddings = model.encode(texts, show_progress_bar=True)

# Convert to numpy float32
embeddings = np.array(embeddings).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# Save FAISS index and mappings
faiss.write_index(index, "faiss_index.index")
np.save("chunks.npy", np.array(texts))
np.save("files.npy", np.array(file_names))

print("✅ FAISS index created successfully!")