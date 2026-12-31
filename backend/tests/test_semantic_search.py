import pytest
import sqlite3
import json
from contextlib import closing

from models import Embedding, Chunk

def test_add_and_retrieve_embedding(db):
    dummy_vector = [0.1, 0.2, 0.3]
    dummy_hash = 'a1b2c3'
    dummy_model = 'testmodel'

    embedding_data = Embedding(
        model = dummy_model,
        vector = dummy_vector,
        content_hash = dummy_hash
    )

    db.add_embedding(embedding_data)

    retrieved_embedding = db.get_embedding_by_hash(dummy_hash, dummy_model)

    assert retrieved_embedding is not None
    assert retrieved_embedding["vector"] == str(dummy_vector)
    assert retrieved_embedding["content_hash"] == dummy_hash
    assert retrieved_embedding["model"] == dummy_model

def test_prevent_duplicate_embedding(db, embedding_id):
    # Exact same embedding is being created with same hash and model as the one created by embedding_id fixture
    dummy_vector = [0.1, 0.2, 0.3]
    dummy_hash = 'a1b2c3'
    dummy_model = 'testmodel'

    embedding_data = Embedding(
        model = dummy_model,
        vector = dummy_vector,
        content_hash = dummy_hash
    )

    with pytest.raises(sqlite3.IntegrityError):
        db.add_embedding(embedding_data)

def test_same_hash_different_models(db, embedding_id):
    # Same hash as embedding_id, different model
    dummy_vector = [0.1, 0.2, 0.3]
    dummy_hash = 'a1b2c3'
    dummy_model = 'testmodel2'

    embedding_data = Embedding(
        model = dummy_model,
        vector = dummy_vector,
        content_hash = dummy_hash
    )

    db.add_embedding(embedding_data)

    different_model_embedding = db.get_embedding_by_hash(dummy_hash, "testmodel")
    retrieved_embedding = db.get_embedding_by_hash(dummy_hash, dummy_model)

    assert retrieved_embedding is not None
    assert different_model_embedding is not None

    assert json.loads(retrieved_embedding["vector"]) == dummy_vector
    assert retrieved_embedding["content_hash"] == dummy_hash
    assert retrieved_embedding["model"] == dummy_model

    assert different_model_embedding["id"] != retrieved_embedding["id"]
    assert different_model_embedding["content_hash"] == retrieved_embedding["content_hash"]
    assert different_model_embedding["model"] == "testmodel"

def test_add_chunk(db, embedding_id, page_id):
    chunk_data = Chunk(
        page_id=page_id,
        position=0,
        text="This is a test chunk",
        embedding_id=embedding_id
    )

    chunk_id = db.add_chunk(chunk_data)

    with closing(db.connect()) as connection:
        retrieved_chunk = connection.execute(
            "SELECT * FROM chunk WHERE id = ?",
            (chunk_id,)
        ).fetchone()

    assert retrieved_chunk is not None
    assert retrieved_chunk["id"] == chunk_id
    assert retrieved_chunk["page_id"] == page_id
    assert retrieved_chunk["position"] == chunk_data.position
    assert retrieved_chunk["text"] == chunk_data.text
    assert retrieved_chunk["embedding_id"] == embedding_id

def test_ignore_duplicate_chunk_position(db, embedding_id, page_id, chunk_id):
    # Position 0 already occupied by chunk made in chunk_id
    chunk_data = Chunk(
        page_id=page_id,
        position=0,
        text="This chunk should not be inserted",
        embedding_id=embedding_id
    )

    db.add_chunk(chunk_data)

    with closing(db.connect()) as connection:
        retrieved_chunks = connection.execute(
            "SELECT * FROM chunk WHERE page_id = ? AND position = ?",
            (page_id, 0)
        ).fetchall()

    assert len(retrieved_chunks) == 1
    assert retrieved_chunks[0]["id"] == chunk_id
    assert retrieved_chunks[0]["embedding_id"] == embedding_id
    assert retrieved_chunks[0]["text"] == "This is a test chunk"

def test_multiple_chunks_share_embedding(db, embedding_id, page_id, chunk_id):
    # Create another chunk referencing the same embedding
    chunk_data = Chunk(
        page_id=page_id,
        position=1,
        text="This is a test chunk",
        embedding_id=embedding_id
    )

    second_chunk_id = db.add_chunk(chunk_data)

    with closing(db.connect()) as connection:
        retrieved_chunks = connection.execute(
            "SELECT * FROM chunk WHERE embedding_id = ?",
            (embedding_id,)
        ).fetchall()

    retrieved_ids = {chunk["id"] for chunk in retrieved_chunks}
    retrieved_embedding_ids = {
        chunk["embedding_id"] for chunk in retrieved_chunks
    }

    assert len(retrieved_chunks) == 2
    assert retrieved_ids == {chunk_id, second_chunk_id}
    assert retrieved_embedding_ids == {embedding_id}