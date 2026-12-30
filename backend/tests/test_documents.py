
import pytest
import sqlite3

from uuid import uuid4
from contextlib import closing


def test_import_document(db):
    document_id = str(uuid4())

    document = {
        "id": document_id,
        "name": "Functions.pdf",
        "path": "/test/functions.pdf",
        "page_count": 2,
        "file_type": "pdf",
        "pages": [
            {"page_number": 1, "text": "First page"},
            {"page_number": 2, "text": "Second page"}
        ]
    }

    db.import_document(document)

    retrieved_document = db.get_document(document_id)

    assert retrieved_document is not None

    for field in ["id", "name", "path", "page_count", "file_type"]:
        assert retrieved_document[field] == document[field]

    assert retrieved_document["created_at"] is not None

    for page in document["pages"]:
        retrieved_page = db.get_document_page(
            document_id, page["page_number"]
        )

        assert retrieved_page is not None
        assert retrieved_page["document_id"] == document_id
        assert retrieved_page["page_number"] == page["page_number"]
        assert retrieved_page["text"] == page["text"]


def test_get_all_documents(db, document_id):
    second_document_id = str(uuid4())

    db.import_document({
        "id": second_document_id,
        "name": "Calculus.pdf",
        "path": "/test/calculus.pdf",
        "page_count": 1,
        "file_type": "pdf",
        "pages": [
            {"page_number": 1, "text": "Differentiation"}
        ]
    })

    documents = db.get_all_documents()

    retrieved_ids = {
        document["id"] for document in documents
    }

    assert len(documents) == 2
    assert retrieved_ids == {document_id, second_document_id}


def test_get_nonexistent_document(db):
    assert db.get_document(str(uuid4())) is None


def test_get_document_page(db, document_id):
    page = db.get_document_page(document_id, 2)

    assert page is not None
    assert page["document_id"] == document_id
    assert page["page_number"] == 2
    assert page["text"] == "Introduction to vector spaces."


def test_get_nonexistent_document_page(db, document_id):
    assert db.get_document_page(document_id, 100) is None


def test_get_page_from_id(db, document_id, page_id):
    page = db.get_page_from_id(page_id)

    assert page is not None
    assert page["id"] == page_id
    assert page["document_id"] == document_id
    assert page["page_number"] == 1
    assert page["text"] == "Introduction to linear algebra."


def test_add_document_page(db, document_id):
    db.add_document_page(document_id, 3, "Third page")

    page = db.get_document_page(document_id, 3)

    assert page is not None
    assert page["document_id"] == document_id
    assert page["page_number"] == 3
    assert page["text"] == "Third page"


def test_prevent_duplicate_page_numbers(db, document_id):
    with pytest.raises(sqlite3.IntegrityError):
        db.add_document_page(
            document_id, 1, "Duplicate page"
        )

    page = db.get_document_page(document_id, 1)

    assert page["text"] == "Introduction to linear algebra."


def test_add_page_to_nonexistent_document(db):
    with pytest.raises(sqlite3.IntegrityError):
        db.add_document_page(
            str(uuid4()), 1, "Invalid page"
        )


def test_import_document_rolls_back_on_failure(db):
    document_id = str(uuid4())

    document = {
        "id": document_id,
        "name": "Invalid.pdf",
        "path": "/test/invalid.pdf",
        "page_count": 2,
        "file_type": "pdf",
        "pages": [
            {"page_number": 1, "text": "Valid page"},
            {"page_number": 1, "text": "Duplicate page"}
        ]
    }

    with pytest.raises(sqlite3.IntegrityError):
        db.import_document(document)

    # Neither the document nor its pages should be persisted
    assert db.get_document(document_id) is None
    assert db.get_document_page(document_id, 1) is None
    assert db.get_all_documents() == []


def test_delete_document_cascades_to_pages(db, document_id):
    with closing(db.connect()) as connection:
        connection.execute(
            "DELETE FROM documents WHERE id = ?",
            (document_id,)
        )

        connection.commit()

        pages = connection.execute(
            "SELECT * FROM pages WHERE document_id = ?",
            (document_id,)
        ).fetchall()

        assert pages == []

    assert db.get_document(document_id) is None
