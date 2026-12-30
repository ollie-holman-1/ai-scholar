import pytest
import sqlite3
from models import FlashcardUpdate

def test_create_flashcard(db, deck_id):
    question = "This is a test flashcard"
    answer = "This is a test answer"

    flashcard_id = db.add_flashcard(deck_id, question, answer)

    retrieved_flashcards = db.get_flashcards_from_deck(deck_id)

    assert len(retrieved_flashcards) == 1

    assert retrieved_flashcards[0]["id"] == flashcard_id
    assert retrieved_flashcards[0]["flashcard_deck_id"] == deck_id
    assert retrieved_flashcards[0]["question"] == question
    assert retrieved_flashcards[0]["answer"] == answer

def test_get_flashcards_from_deck(db, deck_id):
    # Create and add two flashcards to one deck
    flashcard_1_id = db.add_flashcard(deck_id, "First question", "First answer")
    flashcard_2_id = db.add_flashcard(deck_id, "Second question", "Second answer")

    deck_1_ids = [flashcard_1_id, flashcard_2_id]

    # Create and add two flashcards to another deck
    deck_id_2 = db.add_flashcard_deck("Functions")

    db.add_flashcard(deck_id_2, "Third question", "Third answer")
    db.add_flashcard(deck_id_2, "Fourth question", "Fourth answer")

    # Retrieve flashcards from deck 1
    deck_1_flashcards = db.get_flashcards_from_deck(deck_id)

    deck_1_flashcard_deck_ids = {flashcard["flashcard_deck_id"] for flashcard in deck_1_flashcards}
    deck_1_flashcard_ids = {flashcard["id"] for flashcard in deck_1_flashcards}

    assert len(deck_1_flashcards) == 2
    assert deck_1_flashcard_ids == set(deck_1_ids)
    assert deck_1_flashcard_deck_ids == {deck_id}

def test_get_empty_flashcard_deck(db, deck_id):
    empty_deck = db.get_flashcards_from_deck(deck_id)

    assert len(empty_deck) == 0

def test_edit_flashcard_question(db, deck_id, flashcard_id):
    update = FlashcardUpdate(question="This is a new question")

    edited_row = db.edit_flashcard(flashcard_id, update)

    assert edited_row == 1

    retrieved_flashcards = db.get_flashcards_from_deck(deck_id)

    assert len(retrieved_flashcards) == 1
    assert retrieved_flashcards[0]["id"] == flashcard_id
    assert retrieved_flashcards[0]["flashcard_deck_id"] == deck_id
    assert retrieved_flashcards[0]["question"] == update.question
    assert retrieved_flashcards[0]["answer"] == "Test Answer"

def test_edit_flashcard_answer(db, deck_id, flashcard_id):
    update = FlashcardUpdate(answer="This is a new answer")

    edited_row = db.edit_flashcard(flashcard_id, update)

    assert edited_row == 1

    retrieved_flashcards = db.get_flashcards_from_deck(deck_id)

    assert len(retrieved_flashcards) == 1
    assert retrieved_flashcards[0]["id"] == flashcard_id
    assert retrieved_flashcards[0]["flashcard_deck_id"] == deck_id
    assert retrieved_flashcards[0]["question"] == "Test Question"
    assert retrieved_flashcards[0]["answer"] == update.answer

def test_edit_flashcard_question_and_answer(db, deck_id, flashcard_id):
    update = FlashcardUpdate(question="This is a new question", answer="This is a new answer")

    edited_row = db.edit_flashcard(flashcard_id, update)

    assert edited_row == 1

    retrieved_flashcards = db.get_flashcards_from_deck(deck_id)

    assert len(retrieved_flashcards) == 1
    assert retrieved_flashcards[0]["id"] == flashcard_id
    assert retrieved_flashcards[0]["flashcard_deck_id"] == deck_id
    assert retrieved_flashcards[0]["question"] == update.question
    assert retrieved_flashcards[0]["answer"] == update.answer

def test_delete_flashcard(db, deck_id, flashcard_id):
    deleted_rows = db.delete_flashcard(flashcard_id)

    assert deleted_rows == 1

    retrieved_flashcards = db.get_flashcards_from_deck(deck_id)

    assert len(retrieved_flashcards) == 0

def test_create_flashcard_in_nonexistent_deck(db):
    with pytest.raises(sqlite3.IntegrityError):
        db.add_flashcard(100, "Test question", "Test answer")

def test_delete_deck_cascades_to_flashcards(db, deck_id, flashcard_id):
    deleted_deck_rows = db.delete_flashcard_deck(deck_id)

    assert deleted_deck_rows == 1

    connection = db.connect()

    try:
        retrieved_flashcard = connection.execute(
            "SELECT * FROM flashcard WHERE id = ?",
            (flashcard_id,)
        ).fetchone()

        assert retrieved_flashcard is None

    finally:
        connection.close()
