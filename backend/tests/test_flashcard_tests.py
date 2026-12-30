
import pytest
import sqlite3

from uuid import uuid4
from contextlib import closing
from models import FlashcardTestOptions, FlashcardTestResult


# Retrieves the session metadata directly from the database
def get_session(db, session_id):
    with closing(db.connect()) as connection:
        return connection.execute(
            "SELECT * FROM flashcard_test_sessions WHERE id = ?",
            (session_id,)
        ).fetchone()


def test_create_flashcard_test_session(db, populated_deck_id):
    session_id = str(uuid4())

    options = FlashcardTestOptions(
        deckId=[populated_deck_id],
        question_count=3
    )

    created_count = db.create_flashcard_test_session(
        options, session_id
    )

    session = get_session(db, session_id)
    flashcards = db.get_flashcards_for_test(session_id)

    assert created_count == 3
    assert session is not None
    assert session["id"] == session_id
    assert session["question_count"] == 3
    assert session["started_at"] is not None
    assert session["completed_at"] is None
    assert len(flashcards) == 3

    for flashcard in flashcards:
        assert flashcard["session_id"] == session_id
        assert flashcard["result"] is None
        assert flashcard["response_time_ms"] is None
        assert flashcard["answered_at"] is None


def test_create_test_from_selected_decks(db, populated_deck_id):
    second_deck_id = db.add_flashcard_deck("Functions")
    excluded_deck_id = db.add_flashcard_deck("Calculus")

    db.add_flashcard(second_deck_id, "Question 1", "Answer 1")
    db.add_flashcard(excluded_deck_id, "Question 2", "Answer 2")

    session_id = str(uuid4())

    options = FlashcardTestOptions(
        deckId=[populated_deck_id, second_deck_id],
        question_count=6
    )

    created_count = db.create_flashcard_test_session(
        options, session_id
    )

    flashcards = db.get_flashcards_for_test(session_id)

    retrieved_deck_ids = {
        flashcard["flashcard_deck_id"]
        for flashcard in flashcards
    }

    assert created_count == 6
    assert len(flashcards) == 6
    assert retrieved_deck_ids == {
        populated_deck_id, second_deck_id
    }


def test_create_test_from_all_decks(db, populated_deck_id):
    second_deck_id = db.add_flashcard_deck("Functions")

    db.add_flashcard(second_deck_id, "Question", "Answer")

    session_id = str(uuid4())

    options = FlashcardTestOptions(question_count=6)

    created_count = db.create_flashcard_test_session(
        options, session_id
    )

    flashcards = db.get_flashcards_for_test(session_id)

    retrieved_deck_ids = {
        flashcard["flashcard_deck_id"]
        for flashcard in flashcards
    }

    assert created_count == 6
    assert len(flashcards) == 6
    assert retrieved_deck_ids == {
        populated_deck_id, second_deck_id
    }


def test_create_test_with_insufficient_flashcards(
    db, populated_deck_id
):
    session_id = str(uuid4())

    options = FlashcardTestOptions(
        deckId=[populated_deck_id],
        question_count=10
    )

    created_count = db.create_flashcard_test_session(
        options, session_id
    )

    session = get_session(db, session_id)
    flashcards = db.get_flashcards_for_test(session_id)

    assert created_count == 5
    assert session["question_count"] == 5
    assert len(flashcards) == 5


def test_create_test_with_no_flashcards(db, deck_id):
    session_id = str(uuid4())

    options = FlashcardTestOptions(
        deckId=[deck_id],
        question_count=5
    )

    created_count = db.create_flashcard_test_session(
        options, session_id
    )

    assert created_count == 0
    assert get_session(db, session_id) is None
    assert db.get_flashcards_for_test(session_id) == []


def test_test_session_contains_unique_flashcards(db, session_id):
    flashcards = db.get_flashcards_for_test(session_id)

    flashcard_ids = {
        flashcard["flashcard_id"]
        for flashcard in flashcards
    }

    assert len(flashcards) == 3
    assert len(flashcard_ids) == len(flashcards)


def test_retrieve_test_flashcards_in_order(db, session_id):
    flashcards = db.get_flashcards_for_test(session_id)

    positions = [
        flashcard["position"]
        for flashcard in flashcards
    ]

    assert positions == [0, 1, 2]


def test_retrieve_nonexistent_session(db):
    assert db.get_flashcards_for_test(str(uuid4())) == []


@pytest.mark.parametrize("result", [True, False])
def test_submit_flashcard_result(db, session_id, result):
    flashcards = db.get_flashcards_for_test(session_id)
    flashcard_id = flashcards[0]["flashcard_id"]

    test_result = FlashcardTestResult(
        result=result,
        response_time_ms=1500
    )

    updated_rows = db.submit_flashcard_test_result(
        session_id, flashcard_id, test_result
    )

    retrieved_flashcards = db.get_flashcards_for_test(session_id)
    retrieved_flashcard = retrieved_flashcards[0]

    assert updated_rows == 1
    assert retrieved_flashcard["flashcard_id"] == flashcard_id
    assert retrieved_flashcard["result"] == int(result)
    assert retrieved_flashcard["response_time_ms"] == 1500
    assert retrieved_flashcard["answered_at"] is not None

    # Other flashcards should remain unanswered
    for flashcard in retrieved_flashcards[1:]:
        assert flashcard["result"] is None
        assert flashcard["response_time_ms"] is None
        assert flashcard["answered_at"] is None


def test_prevent_duplicate_result_submission(db, session_id):
    flashcards = db.get_flashcards_for_test(session_id)
    flashcard_id = flashcards[0]["flashcard_id"]

    original_result = FlashcardTestResult(
        result=True,
        response_time_ms=1500
    )

    duplicate_result = FlashcardTestResult(
        result=False,
        response_time_ms=9000
    )

    assert db.submit_flashcard_test_result(
        session_id, flashcard_id, original_result
    ) == 1

    original_flashcard = db.get_flashcards_for_test(session_id)[0]

    updated_rows = db.submit_flashcard_test_result(
        session_id, flashcard_id, duplicate_result
    )

    retrieved_flashcard = db.get_flashcards_for_test(session_id)[0]

    assert updated_rows == 0
    assert retrieved_flashcard["result"] == 1
    assert retrieved_flashcard["response_time_ms"] == 1500
    assert (
        retrieved_flashcard["answered_at"]
        == original_flashcard["answered_at"]
    )


def test_submit_result_to_invalid_session(db, flashcard_id):
    test_result = FlashcardTestResult(
        result=True,
        response_time_ms=1000
    )

    updated_rows = db.submit_flashcard_test_result(
        str(uuid4()), flashcard_id, test_result
    )

    assert updated_rows == 0


def test_submit_result_to_invalid_flashcard(db, session_id):
    test_result = FlashcardTestResult(
        result=True,
        response_time_ms=1000
    )

    updated_rows = db.submit_flashcard_test_result(
        session_id, 99999, test_result
    )

    assert updated_rows == 0
    assert get_session(db, session_id)["completed_at"] is None


def test_incomplete_session_timestamp_is_null(db, session_id):
    flashcards = db.get_flashcards_for_test(session_id)

    test_result = FlashcardTestResult(
        result=True,
        response_time_ms=1000
    )

    # Answer all except the final question
    for flashcard in flashcards[:-1]:
        updated_rows = db.submit_flashcard_test_result(
            session_id,
            flashcard["flashcard_id"],
            test_result
        )

        assert updated_rows == 1

    session = get_session(db, session_id)

    assert session["completed_at"] is None


def test_complete_session_timestamp(db, session_id):
    flashcards = db.get_flashcards_for_test(session_id)

    for index, flashcard in enumerate(flashcards):
        test_result = FlashcardTestResult(
            result=index % 2 == 0,
            response_time_ms=1500
        )

        updated_rows = db.submit_flashcard_test_result(
            session_id,
            flashcard["flashcard_id"],
            test_result
        )

        assert updated_rows == 1

        session = get_session(db, session_id)

        if index < len(flashcards) - 1:
            assert session["completed_at"] is None
        else:
            assert session["completed_at"] is not None

    retrieved_flashcards = db.get_flashcards_for_test(session_id)

    assert all(
        flashcard["result"] is not None
        for flashcard in retrieved_flashcards
    )


def test_result_submission_isolated_between_sessions(
    db, deck_id, flashcard_id
):
    first_session_id = str(uuid4())
    second_session_id = str(uuid4())

    options = FlashcardTestOptions(
        deckId=[deck_id],
        question_count=1
    )

    assert db.create_flashcard_test_session(
        options, first_session_id
    ) == 1

    assert db.create_flashcard_test_session(
        options, second_session_id
    ) == 1

    test_result = FlashcardTestResult(
        result=True,
        response_time_ms=1000
    )

    assert db.submit_flashcard_test_result(
        first_session_id, flashcard_id, test_result
    ) == 1

    first_flashcard = db.get_flashcards_for_test(first_session_id)[0]
    second_flashcard = db.get_flashcards_for_test(second_session_id)[0]

    assert first_flashcard["result"] == 1
    assert second_flashcard["result"] is None

    assert get_session(db, first_session_id)["completed_at"] is not None
    assert get_session(db, second_session_id)["completed_at"] is None


def test_result_submission_rolls_back_if_completion_fails(
    db, deck_id, flashcard_id
):
    session_id = str(uuid4())

    options = FlashcardTestOptions(
        deckId=[deck_id],
        question_count=1
    )

    assert db.create_flashcard_test_session(
        options, session_id
    ) == 1

    # Simulate a database failure during session completion
    with closing(db.connect()) as connection:
        connection.execute("""
            CREATE TRIGGER prevent_session_completion
            BEFORE UPDATE OF completed_at
            ON flashcard_test_sessions
            BEGIN
                SELECT RAISE(ABORT, 'Simulated completion failure');
            END;
        """)

        connection.commit()

    test_result = FlashcardTestResult(
        result=True,
        response_time_ms=1000
    )

    with pytest.raises(sqlite3.IntegrityError):
        db.submit_flashcard_test_result(
            session_id, flashcard_id, test_result
        )

    flashcard = db.get_flashcards_for_test(session_id)[0]

    assert flashcard["result"] is None
    assert flashcard["response_time_ms"] is None
    assert flashcard["answered_at"] is None
    assert get_session(db, session_id)["completed_at"] is None


def test_delete_session_cascades_to_test_items(db, session_id):
    with closing(db.connect()) as connection:
        connection.execute(
            "DELETE FROM flashcard_test_sessions WHERE id = ?",
            (session_id,)
        )

        connection.commit()

        remaining_items = connection.execute(
            "SELECT * FROM flashcard_test_item WHERE session_id = ?",
            (session_id,)
        ).fetchall()

        assert remaining_items == []

    assert get_session(db, session_id) is None
