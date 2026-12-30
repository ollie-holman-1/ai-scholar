
import pytest
import sqlite3

from contextlib import closing


def test_add_page_summary(db, page_id):
    summary = "This page introduces linear algebra."

    db.add_summary(page_id, summary)

    retrieved_summary = db.get_summary(page_id)

    assert retrieved_summary is not None
    assert retrieved_summary["page_id"] == page_id
    assert retrieved_summary["summary"] == summary


def test_get_nonexistent_summary(db, page_id):
    assert db.get_summary(page_id) is None


def test_retrieve_correct_page_summary(db, document_id, page_id):
    second_page = db.get_document_page(document_id, 2)

    first_summary = "Introduction to linear algebra."
    second_summary = "Introduction to vector spaces."

    db.add_summary(page_id, first_summary)
    db.add_summary(second_page["id"], second_summary)

    retrieved_summary = db.get_summary(page_id)

    assert retrieved_summary["page_id"] == page_id
    assert retrieved_summary["summary"] == first_summary


def test_add_summary_to_nonexistent_page(db):
    with pytest.raises(sqlite3.IntegrityError):
        db.add_summary(100, "Invalid summary")


def test_prevent_duplicate_page_summary(db, page_id):
    original_summary = "Original summary"

    db.add_summary(page_id, original_summary)

    with pytest.raises(sqlite3.IntegrityError):
        db.add_summary(page_id, "Duplicate summary")

    retrieved_summary = db.get_summary(page_id)

    assert retrieved_summary["summary"] == original_summary


def test_delete_page_cascades_to_summaries(db, page_id):
    db.add_summary(page_id, "Test summary")

    with closing(db.connect()) as connection:
        connection.execute(
            "DELETE FROM pages WHERE id = ?",
            (page_id,)
        )

        connection.commit()

    assert db.get_page_from_id(page_id) is None
    assert db.get_summary(page_id) is None


def test_delete_document_cascades_to_summaries(
    db, document_id, page_id
):
    db.add_summary(page_id, "Test summary")

    with closing(db.connect()) as connection:
        connection.execute(
            "DELETE FROM documents WHERE id = ?",
            (document_id,)
        )

        connection.commit()

    assert db.get_document(document_id) is None
    assert db.get_page_from_id(page_id) is None
    assert db.get_summary(page_id) is None
