import json
import os

BASE_DIR = os.path.dirname(__file__)

ENTITIES_FILE = os.path.join(BASE_DIR, "entities.json")
REL_FILE = os.path.join(BASE_DIR, "relationships.json")
TRIPLES_FILE = os.path.join(BASE_DIR, "triples.json")

with open(ENTITIES_FILE, "r", encoding="utf-8") as f:
    papers = json.load(f)

unique = set()
relationships = []

for paper in papers:
    entities = paper["entities"]

    models = [e["entity"] for e in entities if e["type"] == "MODEL"]
    metrics = [e["entity"] for e in entities if e["type"] == "METRIC"]

    for m in models:
        for met in metrics:
            key = (m, "EVALUATED_BY", met)
            if key not in unique:
                unique.add(key)
                relationships.append({
                    "subject": m,
                    "predicate": "EVALUATED_BY",
                    "object": met
                })

# write relationships.json
with open(REL_FILE, "w", encoding="utf-8") as f:
    json.dump(relationships, f, indent=4)

# write triples.json (IMPORTANT)
triples = [(r["subject"], r["predicate"], r["object"]) for r in relationships]

with open(TRIPLES_FILE, "w", encoding="utf-8") as f:
    json.dump(triples, f, indent=4)
