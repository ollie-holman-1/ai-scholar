import pytest
from database import Database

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