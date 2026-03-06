# entity_extraction.py  (FIXED PATH)

import json
import os

BASE_DIR = os.path.dirname(__file__)

INPUT_FILE = os.path.join(BASE_DIR, "..", "papers.json")
OUTPUT_FILE = os.path.join(BASE_DIR, "entities.json")


MODEL_KEYWORDS = ["CNN", "RNN", "LSTM", "Transformer"]
DOMAIN_KEYWORDS = ["Healthcare", "Finance", "Education"]
METRIC_KEYWORDS = ["Accuracy", "Precision", "Recall"]

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    papers = json.load(f)

all_entities = []

for paper in papers:
    text = paper.get("abstract", "") + " " + paper.get("full_text", "")
    found = []

    for m in MODEL_KEYWORDS:
        if m in text:
            found.append({"entity": m, "type": "MODEL"})

    for d in DOMAIN_KEYWORDS:
        if d in text:
            found.append({"entity": d, "type": "DOMAIN"})

    for met in METRIC_KEYWORDS:
        if met in text:
            found.append({"entity": met, "type": "METRIC"})

    unique = {(e["entity"], e["type"]): e for e in found}

    all_entities.append({
        "paper_id": paper["paper_id"],
        "entities": list(unique.values())
    })

os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(all_entities, f, indent=4)
