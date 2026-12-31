from database import Database

from .chunking import chunk_page, hash_chunk
from .generation import generate_embedding

from models import Embedding, Chunk

import json

# Creates and inserts a chunk and embedding per page given
# Weakness in that, what if content spans multiple pages?
def index_page(db : Database, page_id: int, model: str = "embeddinggemma"):
    page = db.get_page_from_id(page_id)

    if page is None:
        raise ValueError("Page does not exist")

    # Splits page into chunks defined by chunk_page function
    page_chunks = chunk_page(page["text"])

    # Loops through each chunk, using position to understand order
    for position, chunk in enumerate(page_chunks):
        chunk_hash = hash_chunk(chunk) # Generates hash per chunk to prevent duplication

        retrieved_embedding = db.get_embedding_by_hash(chunk_hash, model) # Checks to see if an embedding exists

        if retrieved_embedding is None:
            # Generates and adds vector embedding per page if no embedding exists
            vector = generate_embedding(chunk, model)

            embedding_data = Embedding(
                model = model,
                vector = vector,
                content_hash = chunk_hash
            )

            embedding_id = db.add_embedding(embedding_data)
        else:
            # Gets embedding id if exists
            embedding_id = retrieved_embedding["id"]

        # Creates and adds a chunk with the corresponding embedding id
        chunk_data = Chunk(
            page_id = page_id,
            position = position,
            text = chunk,
            embedding_id = embedding_id
        )

        db.add_chunk(chunk_data)


def index_all_pages(db: Database, model: str = "embeddinggemma"):
    page_list = db.get_all_page_ids()

    failed_pages = []

    for position, page in enumerate(page_list, start=1):
        print(f"Indexing page {position} of {len(page_list)} with id {page["id"]}")

        try:
            index_page(db, page["id"], model)
        except Exception as e:
            print(f"Failed to index page {page["id"]}: {e}")
            failed_pages.append(page["id"])

    print(f"Indexing finished. {len(failed_pages)} pages failed.")

    return failed_pages

# Performs a dot product calculation
def dot_product(u: list[float], v: list[float]) -> float:
    # u, v are vectors

    # 1: check dimensions
    if len(u) != len(v): 
        raise ValueError("Vectors must have equal dimensions")

    # 2: perform calculations
    
    combined_vector_pairs = zip(u, v)
    vector_multiples = []

    for vector_pair in combined_vector_pairs:
        vector_multiples.append(
            vector_pair[0] * vector_pair[1]
        )

    dot_product = sum(vector_multiples)

    return dot_product

def rank_embeddings(query_vector: list[float], embeddings, top_k: int = 5, min_similarity: float = -1.0):
    scored_embeddings = []

    for embedding in embeddings:
        embedding_vector = json.loads(embedding["vector"])

        similarity = dot_product(query_vector, embedding_vector)

        if (similarity >= min_similarity):
            scored_embeddings.append({
                "embedding_id": embedding["id"],
                "score": similarity
            })

    ranked_embeddings = sorted(
        scored_embeddings,
        key=lambda embedding: embedding["score"],
        reverse=True
    )

    return ranked_embeddings[:top_k]