from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse
from services.generation import create_clarification_of_text
import uuid

clarification_router = APIRouter()

# Generate a clarification from selected text
@clarification_router.post('/documents/{document_id}/pages/{page_number}/clarify')
def generate_clarification(document_id: uuid.UUID, page_number: int, text: str, request: Request):
    db = request.app.state.db

    # Obtain document page (important for context)
    document_page = db.get_document_page(document_id, page_number)

    if document_page is None:
            raise HTTPException(status_code=404, detail="Page not found.")

    document_page_text = document_page["text"]

    return StreamingResponse(create_clarification_of_text(document_page_text, text))
