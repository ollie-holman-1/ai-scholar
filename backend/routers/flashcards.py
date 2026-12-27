from fastapi import APIRouter, HTTPException, Request

from services.generation import create_flashcards

import uuid

flashcard_router = APIRouter()

# Todo:
# Automatic errors if parameters not given?
# Consistent return messages across the board

# Creates a flashcard deck
@flashcard_router.post('/flashcard-decks', status_code=201)
async def flashcard_decks(name: str, request: Request):
    if not name.strip():
        raise HTTPException(status_code=400, detail="Please provide a name")
    
    db = request.app.state.db
    flashcard_deck_id = db.add_flashcard_deck(name)

    return {
        'id': flashcard_deck_id,
        'name': name
    }

# Gets flashcard decks
@flashcard_router.get('/all-flashcard-decks',)
async def all_flashcard_decks(request: Request):
    db = request.app.state.db
    flashcard_decks = db.get_all_flashcard_decks()

    return flashcard_decks

# Generate flashcard
@flashcard_router.post('/flashcard-decks/{deck_id}/flashcards/generate')
async def generate_flashcard(deck_id: int, document_id: uuid.UUID, page_number: int, maximum_flashcards: int, request: Request):
    db = request.app.state.db

    document_page = db.get_document_page(document_id, page_number)

    if document_page is None:
        raise HTTPException(status_code=404, detail='Page does not exist')

    if db.get_flashcard_deck(deck_id) == []:
        raise HTTPException(status_code=404, detail='Deck ID does not exist')

    if maximum_flashcards <= 0:
        raise HTTPException(status_code=400, detail='Invalid Flashcard Number')

    page_id = document_page["id"]
    page_content = document_page["text"]

    # Generate Flashcards
    generated_flashcards = create_flashcards(page_content, maximum_flashcards)

    # Add Flashcards to DB
    new_flashcards = db.add_multiple_flashcards(deck_id, page_id, generated_flashcards)

    return new_flashcards

# Get flashcards belonging to deck
@flashcard_router.get('/flashcard-decks/{deck_id}/flashcards')
async def get_flashcards_from_deck(deck_id: int, request: Request):
    db = request.app.state.db

    flashcard_deck_from_id = db.get_flashcard_deck(deck_id)

    if flashcard_deck_from_id == []:
        raise HTTPException(status_code=404, detail='Deck ID does not exist')

    flashcards_from_deck = db.get_flashcards_from_deck(deck_id)

    response_data = {
        "id": deck_id,
        "name": flashcard_deck_from_id["name"],
        "flashcards": flashcards_from_deck
    }

    return response_data

# Deletes a flashcard deck
@flashcard_router.delete('/flashcard-decks/{deck_id}/flashcards')
async def delete_flashcard_from_deck(deck_id: int, request: Request):
    db = request.app.state.db

    attempt_flashcard_delete = db.delete_flashcard_deck(deck_id)

    if (attempt_flashcard_delete == 0):
        raise HTTPException(status_code=404, detail='Deck ID does not exist')

    return attempt_flashcard_delete

# Renames a flashcard deck
@flashcard_router.patch('/flashcard-decks/{deck_id}/flashcards')
async def rename_flashcard_from_deck(deck_id: int, name: str, request: Request):
    db = request.app.state.db

    attempt_flashcard_rename = db.rename_flashcard_deck(deck_id, name)

    if (attempt_flashcard_rename == 0):
        raise HTTPException(status_code=404, detail='Deck ID does not exist')

    return attempt_flashcard_rename