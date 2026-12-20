from fastapi import APIRouter, HTTPException, Request

from services.generation import create_flashcard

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

# # Creates a summary of a specific page in a document and updates its JSON
# @summary_router.post('/documents/{document_id}/summary/{page_number}')
# async def create_summary(document_id: uuid.UUID, page_number: int, request: Request):
#     db = request.app.state.db

#     document_page = db.get_document_page(document_id, page_number)
    
#     if document_page is None:
#         raise HTTPException(status_code=404, detail="Page not found.")

#     # Obtains page id and text for summary generation
#     document_page_id = document_page["id"]
#     document_page_text = document_page["text"]

#     # Checks if summary already exists to save unnecessary requests
#     existing_summary = db.get_summary(document_page_id)

#     if existing_summary is not None:
#         return {"page-summary": existing_summary["summary"]}

#     # Generates summary
#     summary = create_summary_of_document_page(document_page_text)

#     db.add_summary(document_page_id, summary)

#     return {"page-summary": summary}

# # Returns the summary of a specific document based on the provided document_id
# @summary_router.get('/documents/{document_id}/summary/{page_number}')
# async def get_document_summary(document_id: uuid.UUID, page_number: int, request: Request):
#     db = request.app.state.db

#     # Obtains page and checks if exists
#     document_page = db.get_document_page(document_id, page_number)

#     if document_page is None:
#         raise HTTPException(status_code=404, detail="Page not found.")

#     document_page_id = document_page["id"]

#     # Searches for a summary under said page_id
#     document_summary = db.get_summary(document_page_id)

#     # Returns summary status, helps dictate whether to generate
#     if document_summary is None:
#         return {"cached": False}

#     return {"cached": True, "page-summary": document_summary["summary"]}