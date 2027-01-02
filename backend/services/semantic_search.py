from database import Database

from .chunking import chunk_page, chunk_page_overlap, hash_chunk, chunk_by_heading
from .generation import generate_embedding, format_document, format_query

from models import Embedding, Chunk, IndexStatus

import json

# Creates and inserts a chunk and embedding per page given
# Weakness in that, what if content spans multiple pages?
def index_page(db : Database, page_id: int, model: str = "embeddinggemma"):
    page = db.get_page_from_id(page_id)

    if page is None:
        raise ValueError("Page does not exist")

    # Splits page into chunks defined by chunk_page_overlap function
    # View experiments for details on why I chose this method
    # page_chunks = chunk_page_overlap(page["text"]) # overlapping function
    page_chunks = chunk_by_heading(page["text"]) # overlapping function

    # Loops through each chunk, using position to understand order
    for position, chunk in enumerate(page_chunks):
        formatted_chunk = format_document(chunk)
        chunk_hash = hash_chunk(formatted_chunk) # Generates hash per chunk to prevent duplication

        retrieved_embedding = db.get_embedding_by_hash(chunk_hash, model) # Checks to see if an embedding exists

        if retrieved_embedding is None:
            # Generates and adds vector embedding per page if no embedding exists
            vector = generate_embedding(formatted_chunk, model)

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

# Indexes a document from a document_id
def index_document(db : Database, document_id, model: str = "embeddinggemma"):
    # Checks document exists
    if db.get_document(document_id) is None: return

    # Update index status
    db.update_document_index_status(document_id, "indexing")

    # Get page ids
    page_ids = db.get_document_page_ids(document_id)

    for page in page_ids:
        try:
            index_page(db, page["id"], model)
        except Exception as e:
            # Update index status
            db.update_document_index_status(document_id, "failed")

            # Log error
            print(f"Error whilst indexing page with id {page["id"]}: {e}")
            return

    # Update index status
    db.update_document_index_status(document_id, "indexed")

# Indexes all the current pages within the database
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

# Ranks embeddings based on cosine similarity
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

# Performs search
# TODO: Benchmark
def perform_search(
        db: Database, 
        search_query: str, 
        model: str = "embeddinggemma",
        top_k: int = 5,
        min_similarity: float = -1.0):
    # Generate embedding from the search query
    search_embedding = generate_embedding(search_query, model)

    # Collect all embeddings that match the model
    content_embeddings = db.get_all_embeddings(model)

    # Rank and return the top_k results
    # TODO: find good values for top_k and similarity
    ranked_results = rank_embeddings(
        search_embedding,
        content_embeddings,
        top_k,
        min_similarity
    )

    # Fetch the chunk content from the returned embedding_ids
    search_results = []

    for result in ranked_results:
        # TODO: make this into a function that results all chunks given a list of ids in one transaction
        chunks = db.get_chunks_by_embedding_id(result["embedding_id"])

        if not chunks: 
            continue

        sources = [
            {
                "document_id": chunk["document_id"],
                "document_name": chunk["document_name"],
                "page_id": chunk["page_id"],
                "page_number": chunk["page_number"],
                "chunk_id": chunk["chunk_id"],
            }
            for chunk in chunks
        ]

        search_results.append({
            "embedding_id": result["embedding_id"],
            "score": result["score"],
            "text": chunks[0]["text"],
            "sources": sources
        })


    return search_results