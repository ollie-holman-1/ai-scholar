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
