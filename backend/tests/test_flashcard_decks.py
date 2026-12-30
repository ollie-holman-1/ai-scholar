import pytest
import sqlite3

def test_database_connection(db):
    connection = db.connect()

    assert connection is not None

    connection.close()

def test_create_flashcard_deck(db):
    deck_name = "Linear Algebra"

    added_row_id = db.add_flashcard_deck(deck_name)
    retrieved_row = db.get_flashcard_deck(added_row_id)

    assert retrieved_row is not None
    assert retrieved_row["name"] == deck_name
    assert retrieved_row["id"] == added_row_id

def test_get_all_flashcard_decks(db):
    deck_names = ["Linear Algebra", "Equivalence Relations", "Functions"]

    created_deck_ids = []

    for deck in deck_names:
        created_deck_id = db.add_flashcard_deck(deck)
        created_deck_ids.append(created_deck_id)

    all_decks = db.get_all_flashcard_decks()

    retrieved_names = {deck["name"] for deck in all_decks}
    retrieved_ids = {deck["id"] for deck in all_decks}

    assert len(all_decks) == len(deck_names)
    assert retrieved_names == set(deck_names)
    assert retrieved_ids == set(created_deck_ids)

def test_get_nonexistent_flashcard_deck(db):
    non_existent_deck = db.get_flashcard_deck(100)

    assert non_existent_deck is None

def test_rename_flashcard_deck(db):
    deck_name = "Linear Algebra"
    new_name = "Functions"

    added_row_id = db.add_flashcard_deck(deck_name)

    assert added_row_id is not None

    edited_row = db.rename_flashcard_deck(added_row_id, new_name)

    assert edited_row is not None

    retrieved_row = db.get_flashcard_deck(added_row_id)
    
    assert edited_row["name"] == new_name
    assert retrieved_row["name"] == new_name

def test_delete_flashcard_deck(db):
    deck_name = "Linear Algebra"

    added_row_id = db.add_flashcard_deck(deck_name)
    deleted_row = db.delete_flashcard_deck(added_row_id)

    assert deleted_row == 1
    assert db.get_flashcard_deck(added_row_id) is None

def test_create_duplicate_flashcard_deck(db):
    deck_name = "Linear Algebra"

    added_row_id = db.add_flashcard_deck(deck_name)

    assert added_row_id is not None

    # Unique constraint raises an error
    # .raises allows this
    with pytest.raises(sqlite3.IntegrityError):
        db.add_flashcard_deck(deck_name)

    similar_deck_name = "linear algebra"

    with pytest.raises(sqlite3.IntegrityError):
            db.add_flashcard_deck(similar_deck_name)

    assert len(db.get_all_flashcard_decks()) == 1

def test_create_empty_flashcard_deck_name(db):
    empty_name_1 = ""

    with pytest.raises(sqlite3.IntegrityError):
        db.add_flashcard_deck(empty_name_1)

    empty_name_2 = " "

    with pytest.raises(sqlite3.IntegrityError):
        db.add_flashcard_deck(empty_name_2)

    assert len(db.get_all_flashcard_decks()) == 0
