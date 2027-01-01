from models import Chunk, Embedding
import json

class SemanticSearchMixin:
    # Get embedding by hash
    def get_embedding_by_hash(self, content_hash, model):
        params = (content_hash, model)

        query = """
            SELECT * FROM embedding
            WHERE content_hash = ? AND model = ?
        """

        return self.query_database(query, params, 'Get embedding from hash', method='select_single')

    # Add chunk
    def add_chunk(self, chunk: Chunk):
        params = (
            chunk.page_id,
            chunk.position,
            chunk.text,
            chunk.embedding_id
        )

        # Conflict query does nothing if page_id, position already exist
        query = """
            INSERT INTO chunk (page_id, position, text, embedding_id)
            VALUES (?, ?, ?, ?) 
            ON CONFLICT (page_id, position) DO NOTHING
        """

        return self.query_database(query, params, 'Add chunk')

    # Add embedding
    def add_embedding(self, embedding: Embedding):
        params = (
            embedding.model,
            json.dumps(embedding.vector),
            embedding.content_hash
        )

        query = """
            INSERT INTO embedding (model, vector, content_hash)
            VALUES (?, ?, ?)
        """

        return self.query_database(query, params, 'Add embedding')

    # Ger all embeddings based on model
    def get_all_embeddings(self, model: str):
        params = (model,)

        query = """
            SELECT * FROM embedding 
            WHERE model = ?
            AND EXISTS (
                SELECT 1
                FROM chunk
                WHERE chunk.embedding_id = embedding.id
            )
        """

        return self.query_database(query, params, "Get all embeddings", method="select_multiple");

    # TODO: create a bulk query that collects from a list of embedding ids
    def get_chunks_by_embedding_id(self, embedding_id: int):
        params = (embedding_id,)

        query = """
            SELECT 
                chunk.id as chunk_id,
                chunk.text,
                chunk.position,
                chunk.embedding_id,
                pages.id AS page_id,
                pages.page_number,
                documents.id AS document_id,
                documents.name AS document_name
            FROM chunk
            INNER JOIN pages
                ON chunk.page_id = pages.id
            INNER JOIN documents
                on pages.document_id = documents.id
            WHERE embedding_id = ?
        """

        return self.query_database(query, params, "Get chunk by embedding id", method="select_multiple")
