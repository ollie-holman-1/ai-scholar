# Claude generated this script to automate chunking strategy benchmarking
# The previous benchmark script required manual input on how similar content was, introducing bias and time constraints
# This version does so automatically. I have retained the old version for safekeeping and documentation

# Comapres between:
# chunk_page -> fixed length chunking at 200 words
# chunk_page_ovarlap -> 200 word chunking with 50 word overlap between chunks
# chunk_by_heading -> chunks based on a regex of pre-determined headers

# Results are in results/chunking_comparison.json

import json
import sqlite3
import sys

from services.chunking import chunk_by_heading, chunk_page, chunk_page_overlap
from services.generation import generate_embedding

DB_PATH = "file:scholar.db?mode=ro"
QUESTIONS = "experiments/semantic_search/questions.json"
OUTPUT = "experiments/semantic_search/results/chunking_comparison.json"


def load_pages():
    connection = sqlite3.connect(DB_PATH, uri=True)
    rows = connection.execute(
        "SELECT documents.name, pages.page_number, pages.text "
        "FROM pages JOIN documents ON documents.id = pages.document_id"
    ).fetchall()
    connection.close()
    return rows


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def first_correct_rank(query_vector, index, question, top_k=5):
    """Rank of the first correct page, counting each page only once."""
    seen = []
    for _, page in sorted(((dot(query_vector, v), p) for v, p in index), reverse=True):
        if page not in seen:
            seen.append(page)
        if len(seen) == top_k:
            break

    correct = {(question["source_document"], n) for n in question["source_pages"]}
    return next((rank for rank, page in enumerate(seen, 1) if page in correct), None)


def main():
    with open(QUESTIONS) as file:
        questions = json.load(file)

    # Each question is labelled dev or held_out; --held-out runs the held-out set
    held_out = "--held-out" in sys.argv
    questions = [q for q in questions if (q["split"] == "held_out") == held_out]

    pages = load_pages()
    available = {(name, number) for name, number, _ in pages}
    missing = [q["id"] for q in questions
               if any((q["source_document"], n) not in available for n in q["source_pages"])]
    if missing:
        sys.exit(f"Source pages not in the database for questions {missing}. "
                 "Upload those documents or fix the file names in questions.json.")

    query_vectors = {q["id"]: generate_embedding(f"task: search result | query: {q['query']}")
                     for q in questions}
    cache = {}
    report = {}

    chunkers = {"fixed": chunk_page, "overlap": chunk_page_overlap, "heading": chunk_by_heading}

    for label, chunker in chunkers.items():
        index = []
        for name, number, text in pages:
            for chunk in chunker(text):
                if not chunk.strip():
                    continue
                if chunk not in cache:
                    cache[chunk] = generate_embedding(f"title: none | text: {chunk}")
                index.append((cache[chunk], (name, number)))

        ranks = {q["id"]: first_correct_rank(query_vectors[q["id"]], index, q)
                 for q in questions}
        report[label] = {
            "chunks": len(index),
            "hit_at_1": sum(r == 1 for r in ranks.values()) / len(ranks),
            "hit_at_5": sum(r is not None for r in ranks.values()) / len(ranks),
            "mrr_at_5": sum(1 / r for r in ranks.values() if r) / len(ranks),
            "ranks": ranks,
        }

    print(f"\n{'Method':<10}{'Chunks':>8}{'Hit@1':>9}{'Hit@5':>9}{'MRR@5':>9}")
    for name, m in report.items():
        print(f"{name:<10}{m['chunks']:>8}{m['hit_at_1']:>9.1%}"
              f"{m['hit_at_5']:>9.1%}{m['mrr_at_5']:>9.3f}")

    print("\nRank of first correct page (- means not in the top 5)")
    print("Question  " + "".join(f"{n:>9}" for n in report))
    for q in questions:
        row = "".join(f"{str(m['ranks'][q['id']] or '-'):>9}" for m in report.values())
        print(f"{q['id']:<10}{row}")

    output = OUTPUT.replace(".json", "_held_out.json") if held_out else OUTPUT
    with open(output, "w") as file:
        json.dump(report, file, indent=4)
    print(f"\nSaved to {output}")


if __name__ == "__main__":
    main()
