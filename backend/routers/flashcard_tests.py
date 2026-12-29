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
