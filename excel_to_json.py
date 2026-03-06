import pandas as pd
import json

def read_text(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()

df = pd.read_excel("Paper_Details.xlsx")
df.columns = df.columns.str.strip()  # clean headers

papers = []

for _, row in df.iterrows():
    paper = {
        "paper_id": row["PaperID"],
        "title": row["Title"],
        "abstract": read_text(row["AbstractFile"]),
        "full_text": read_text(row["FullTextFile"]),
        "references": read_text(row["Reference"])  # ← NOT ReferenceFile
    }
    papers.append(paper)

with open("papers.json", "w", encoding="utf-8") as f:
    json.dump(papers, f, indent=4, ensure_ascii=False)

print("Excel → JSON conversion completed successfully.")
