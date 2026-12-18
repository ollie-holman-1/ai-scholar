from fastapi import APIRouter, HTTPException
from pathlib import Path
import json
import uuid
from services import *

summary_router = APIRouter()

# TODO:
# Change from /documents to /summaries to match routing convention

# Creates a summary of a specific page in a document and updates its JSON
@summary_router.post('/documents/{document_id}/summary/{page_number}')
async def create_summary(document_id: uuid.UUID, page_number: int):
    json_file_path = Path(f"jsons/{document_id}.json")

    if not json_file_path.exists():
        raise HTTPException(status_code=404, detail="Document not found.")

    with open(json_file_path, "r") as json_file:
        document_data = json.load(json_file)

    page_count = document_data["page_count"]

    # Ensure page is within the valid range
    if (page_number < 1 or page_number > page_count):
        raise HTTPException(status_code=400, detail=f"Invalid page number. Please provide a page number between 1 and {page_count}.")

    page = document_data["pages"][page_number - 1]  # Adjusting for 0-based index

    # Fetch page content and summary
    page_content = page["text"]  # Adjusting for 0-based index
    page_summary = page.get("summary")

    # If a summary already exists for the page, return it. Otherwise, create a new summary.
    if (page_summary is not None):
        return {"page-summary": page_summary}

    # Create summary of the page content and update JSON
    summary = create_summary_of_document_page(page_content)
    update_document_summary(json_file_path, page_number, summary)

    return {"page-summary": summary}

# Returns the summary of a specific document based on the provided document_id
@summary_router.get('/documents/{document_id}/summary/{page_number}')
async def get_document_summary(document_id: uuid.UUID, page_number: int):
    json_file_path = Path(f"jsons/{document_id}.json")

    if not json_file_path.exists():
        raise HTTPException(status_code=404, detail="Document not found.")

    with open(json_file_path, "r") as json_file:
        document_data = json.load(json_file)

    page_count = document_data["page_count"]

    # Ensure page is within the valid range
    if (page_number < 1 or page_number > page_count):
        raise HTTPException(status_code=400, detail=f"Invalid page number. Please provide a page number between 1 and {page_count}.")

    page = document_data["pages"][page_number - 1]  # Adjusting for 0-based index

    # Fetch page content and summary
    page_content = page["text"]  # Adjusting for 0-based index
    page_summary = page.get("summary")

    # If a summary already exists for the page, return it. Otherwise, create a new summary.
    if (page_summary is not None):
        return {"cached": True,"page-summary": page_summary}

    return {"cached": False}