from fastapi import APIRouter, HTTPException, Request

from services.generation import create_flashcards

from models import FlashcardTestOptions, FlashcardTestResult

import uuid

flashcard_tests_router = APIRouter()

# Todo:
# Consistent return messages across the board

# Creates a flashcard test session
@flashcard_tests_router.post('/flashcard-test')
async def flashcard_test(options: FlashcardTestOptions, request: Request):
    db = request.app.state.db
    flashcard_test_options = options.model_dump(exclude_unset=True)

    # Options validation
    if any(value is None for value in flashcard_test_options.values()):
        raise HTTPException(status_code=422, detail="Invalid flashcard options content.")
    
    # Generate a unique id to create a new flashcard test session
    flashcard_session_id = str(uuid.uuid4())

    # Creates flashcard test session in DB
    question_count = db.create_flashcard_test_session(
        options, flashcard_session_id
    )

    if question_count == 0:
        raise HTTPException(status_code=422, detail="No flashcards available for this test.")

    return {
        'session_id': flashcard_session_id,
    }


# Gets flashcard decks
@flashcard_tests_router.get('/flashcard-test/{session_id}')
async def flashcard_decks(request: Request, session_id: uuid.UUID):
    db = request.app.state.db

    flashcard_test_items = db.get_flashcards_for_test(str(session_id))

    if flashcard_test_items is None:
        raise HTTPException(status_code=404, detail='Session does not exist')

    return flashcard_test_items

# Adds a flashcard test result
@flashcard_tests_router.patch('/flashcard-test/{session_id}/flashcards/{flashcard_id}')
async def submit_flashcard_test_result(session_id: uuid.UUID, flashcard_id: int, result: FlashcardTestResult, request: Request):
    db = request.app.state.db

    updated_rows = db.submit_flashcard_test_result(str(session_id), flashcard_id, result)

    if (updated_rows == 0):
        raise HTTPException(status_code=404, detail='Flashcard does not exist')

    return updated_rows

# # Gets flashcard decks
# @flashcard_router.get('/all-flashcard-decks',)
# async def all_flashcard_decks(request: Request):
#     db = request.app.state.db
#     flashcard_decks = db.get_all_flashcard_decks()

#     return flashcard_decks

# # Generate flashcard
# @flashcard_router.post('/flashcard-decks/{deck_id}/flashcards/generate')
# async def generate_flashcard(deck_id: int, document_id: uuid.UUID, page_number: int, maximum_flashcards: int, request: Request):
#     db = request.app.state.db

#     document_page = db.get_document_page(document_id, page_number)

#     if document_page is None:
#         raise HTTPException(status_code=404, detail='Page does not exist')

#     if db.get_flashcard_deck(deck_id) == []:
#         raise HTTPException(status_code=404, detail='Deck ID does not exist')

#     if maximum_flashcards <= 0:
#         raise HTTPException(status_code=400, detail='Invalid Flashcard Number')

#     page_id = document_page["id"]
#     page_content = document_page["text"]

#     # Generate Flashcards
#     generated_flashcards = create_flashcards(page_content, maximum_flashcards)

#     # Add Flashcards to DB
#     new_flashcards = db.add_multiple_flashcards(deck_id, page_id, generated_flashcards)

#     return new_flashcards

# # Edits a flashcard
# @flashcard_router.patch('/flashcards/{flashcard_id}')
# async def edit_flashcard(flashcard_id: int, flashcard_changes: FlashcardUpdate, request: Request):
#     db = request.app.state.db

#     flashcard_update = flashcard_changes.model_dump(exclude_unset=True)

#     if not flashcard_update:
#         raise HTTPException(status_code=422, detail="No changes provided.")

#     if any(value is None or not value.strip() for value in flashcard_update.values()):
#         raise HTTPException(status_code=422, detail="Invalid flashcard content.")

#     # Pass PyDantic model of changes to the DB
#     attempt_flashcard_edit = db.edit_flashcard(flashcard_id, flashcard_changes)

#     if (attempt_flashcard_edit == 0):
#         raise HTTPException(status_code=404, detail='Flashcard does not exist')

#     return attempt_flashcard_edit

# # Deletes a flashcard
# @flashcard_router.delete('/flashcards/{flashcard_id}')
# async def delete_flashcard_deck(flashcard_id: int, request: Request):
#     db = request.app.state.db

#     attempt_flashcard_delete = db.delete_flashcard(flashcard_id)

#     if (attempt_flashcard_delete == 0):
#         raise HTTPException(status_code=404, detail='Flashcard ID does not exist')

#     return attempt_flashcard_delete

# # Get flashcards belonging to deck
# @flashcard_router.get('/flashcard-decks/{deck_id}/flashcards')
# async def get_flashcards_from_deck(deck_id: int, request: Request):
#     db = request.app.state.db

#     flashcard_deck_from_id = db.get_flashcard_deck(deck_id)

#     if flashcard_deck_from_id == []:
#         raise HTTPException(status_code=404, detail='Deck ID does not exist')

#     flashcards_from_deck = db.get_flashcards_from_deck(deck_id)

#     response_data = {
#         "id": deck_id,
#         "name": flashcard_deck_from_id["name"],
#         "flashcards": flashcards_from_deck
#     }

#     return response_data

# # Deletes a flashcard deck
# @flashcard_router.delete('/flashcard-decks/{deck_id}/flashcards')
# async def delete_flashcard_deck(deck_id: int, request: Request):
#     db = request.app.state.db

#     attempt_deck_delete = db.delete_flashcard_deck(deck_id)

#     if (attempt_deck_delete == 0):
#         raise HTTPException(status_code=404, detail='Deck ID does not exist')

#     return attempt_deck_delete

# # Renames a flashcard deck
# @flashcard_router.patch('/flashcard-decks/{deck_id}/flashcards')
# async def rename_flashcard_from_deck(deck_id: int, name: str, request: Request):
#     db = request.app.state.db

#     attempt_flashcard_rename = db.rename_flashcard_deck(deck_id, name)

#     if (attempt_flashcard_rename == 0):
#         raise HTTPException(status_code=404, detail='Deck ID does not exist')

#     return attempt_flashcard_rename