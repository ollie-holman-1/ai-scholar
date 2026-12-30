
import pytest
import sqlite3

from contextlib import closing
from models import FlashcardList


def test_add_flashcard_source(db, flashcard_id, page_id):
    db.add_flashcard_source(flashcard_id, page_id)

    sources = db.get_flashcard_source(page_id)

    assert len(sources) == 1
    assert sources[0]["flashcard_id"] == flashcard_id
    assert sources[0]["page_id"] == page_id


def test_prevent_duplicate_flashcard_source(
    db, flashcard_id, page_id
):
    db.add_flashcard_source(flashcard_id, page_id)

    with pytest.raises(sqlite3.IntegrityError):
        db.add_flashcard_source(flashcard_id, page_id)

    assert len(db.get_flashcard_source(page_id)) == 1


def test_add_flashcard_source_to_nonexistent_page(db, flashcard_id):
    with pytest.raises(sqlite3.IntegrityError):
        db.add_flashcard_source(flashcard_id, 99999)


def test_delete_flashcard_cascades_to_sources(
    db, flashcard_id, page_id
):
    db.add_flashcard_source(flashcard_id, page_id)

    assert db.delete_flashcard(flashcard_id) == 1
    assert db.get_flashcard_source(page_id) == []


def test_delete_page_cascades_to_sources(
    db, deck_id, flashcard_id, page_id
):
    db.add_flashcard_source(flashcard_id, page_id)

    with closing(db.connect()) as connection:
        connection.execute(
            "DELETE FROM pages WHERE id = ?",
            (page_id,)
        )

        connection.commit()

    assert db.get_flashcard_source(page_id) == []

    # The flashcard itself should remain
    flashcards = db.get_flashcards_from_deck(deck_id)

    assert len(flashcards) == 1
    assert flashcards[0]["id"] == flashcard_id


def test_add_multiple_flashcards(db, deck_id, page_id):
    flashcards = FlashcardList(
        flashcards=[
            {"question": "Question 1", "answer": "Answer 1"},
            {"question": "Question 2", "answer": "Answer 2"},
            {"question": "Question 3", "answer": "Answer 3"}
        ]
    )

    created_flashcards = db.add_multiple_flashcards(
        deck_id, page_id, flashcards
    )

    retrieved_flashcards = db.get_flashcards_from_deck(deck_id)
    sources = db.get_flashcard_source(page_id)

    created_ids = {
        flashcard["id"] for flashcard in created_flashcards
    }

    retrieved_ids = {
        flashcard["id"] for flashcard in retrieved_flashcards
    }

    source_ids = {
        source["flashcard_id"] for source in sources
    }

    expected_content = {
        (flashcard.question, flashcard.answer)
        for flashcard in flashcards.flashcards
    }

    retrieved_content = {
        (flashcard["question"], flashcard["answer"])
        for flashcard in retrieved_flashcards
    }

    assert len(created_flashcards) == 3
    assert len(retrieved_flashcards) == 3
    assert len(sources) == 3
    assert created_ids == retrieved_ids == source_ids
    assert expected_content == retrieved_content


def test_add_multiple_flashcards_rolls_back_on_failure(db, deck_id):
    flashcards = FlashcardList(
        flashcards=[
            {"question": "Question 1", "answer": "Answer 1"},
            {"question": "Question 2", "answer": "Answer 2"}
        ]
    )

    # Invalid page ID should cause source insertion to fail
    with pytest.raises(sqlite3.IntegrityError):
        db.add_multiple_flashcards(deck_id, 99999, flashcards)

    # Flashcard insertion should also be rolled back
    assert db.get_flashcards_from_deck(deck_id) == []
