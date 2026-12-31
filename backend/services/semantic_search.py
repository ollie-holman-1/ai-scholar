from database import Database

from .chunking import chunk_page, hash_chunk
from .generation import generate_embedding

from models import Embedding, Chunk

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




        