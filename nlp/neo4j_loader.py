from neo4j import GraphDatabase
import json
import os

# --- Neo4j Connection ---
URI = "bolt://localhost:7687"
USERNAME = "neo4j"
PASSWORD = "suke12345"   # 🔴 change this

driver = GraphDatabase.driver("neo4j://127.0.0.1:7687", auth=("neo4j", "suke12345"))


BASE_DIR = os.path.dirname(__file__)
TRIPLES_FILE = os.path.join(BASE_DIR, "triples.json")

# --- Load Triples ---
with open(TRIPLES_FILE, "r", encoding="utf-8") as f:
    triples = json.load(f)

def create_graph(tx, subject, predicate, obj):
    query = f"""
    MERGE (a:Entity {{name: $subject}})
    MERGE (b:Entity {{name: $object}})
    MERGE (a)-[:{predicate}]->(b)
    """
    tx.run(query, subject=subject, object=obj)

with driver.session() as session:
    for triple in triples:
        subject, predicate, obj = triple
        session.execute_write(create_graph, subject, predicate, obj)


print("✅ Graph successfully loaded into Neo4j!")
driver.close()
