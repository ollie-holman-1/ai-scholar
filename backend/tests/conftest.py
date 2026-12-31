import pytest
from database import Database
from uuid import uuid4
from models import FlashcardTestOptions, Embedding, Chunk

# Creates a test database to be used to test features 
# Every test will receive a fresh database 
@pytest.fixture
def db(tmp_path):
    database_path = tmp_path / "test.db"

    return Database(database_path)

# Prevents a lot of duplicate code by providing an existing deck
@pytest.fixture
def deck_id(db):
    return db.add_flashcard_deck("Linear Algebra")

# Creates a test flashcard and returns its ID
@pytest.fixture
def flashcard_id(db, deck_id):
    return db.add_flashcard(deck_id, "Test Question", "Test Answer")

# Creates a document containing two pages
@pytest.fixture
def document_id(db):
    document_id = str(uuid4())

    document = {
        "id": document_id,
        "name": "Linear Algebra.pdf",
        "path": "/test/linear-algebra.pdf",
        "page_count": 2,
        "file_type": "pdf",
        "pages": [
            {
                "page_number": 1,
                "text": "Introduction to linear algebra."
            },
            {
                "page_number": 2,
                "text": "Introduction to vector spaces."
            }
        ]
    }

    db.import_document(document)

    return document_id

# Returns ID of existing document page
@pytest.fixture
def page_id(db, document_id):
    page = db.get_document_page(document_id, 1)

    return page["id"]

# Create deck containing 5 flashcards
@pytest.fixture
def populated_deck_id(db, deck_id):
    for i in range(5):
        db.add_flashcard(
            deck_id,
            f"Test question: { i + 1 }",
            f"Test answer { i + 1 }"
        )

    return deck_id

# Creates a test session containing 3 flashcards
@pytest.fixture
def session_id(db, populated_deck_id):
    session_id = str(uuid4())

    options = FlashcardTestOptions(
        deckId = [populated_deck_id],
        question_count=3
    )

    created_count = db.create_flashcard_test_session(
        options, session_id
    )

    assert created_count == 3

    return session_id

# Create an embedding
@pytest.fixture
def embedding_id(db):
    dummy_vector = [0.1, 0.2, 0.3]
    dummy_hash = 'a1b2c3'
    dummy_model = 'testmodel'

    embedding_data = Embedding(
        model = dummy_model,
        vector = dummy_vector,
        content_hash = dummy_hash
    )

    return db.add_embedding(embedding_data)

# Create a chunk
@pytest.fixture
def chunk_id(db, embedding_id, page_id):
    chunk_data = Chunk(
        page_id=page_id,
        position=0,
        text="This is a test chunk",
        embedding_id=embedding_id
    )

    return db.add_chunk(chunk_data)