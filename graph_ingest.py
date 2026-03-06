import os

def read_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()

# Loop for 10 papers
for i in range(1, 11):
    try:
        abstract = read_file(f"Paper{i}_Abstract_Insights.txt")
        fulltext = read_file(f"Paper{i}_FullText.txt")
        references = read_file(f"Paper{i}_Reference.txt")

        print(f"\n===== PAPER {i} INGESTED =====")
        print("ABSTRACT:", abstract[:200])
        print("FULL TEXT:", fulltext[:200])
        print("REFERENCES:", references[:200])

    except FileNotFoundError:
        print(f"Paper {i} files not found.")

print("\nAll papers ingestion completed.")
