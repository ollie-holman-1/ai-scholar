from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from pathlib import Path

import uuid

from services import *

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Handles File Uploads

# We use UploadFile as it handles bigger file sizes without taking up too much memory. Also holds on to metadata
# To-do:
# 1) Proper file validation (check if it's a PDF)
# 2) Better logging

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile):
    # Rough check to see if PDF based on extension
    file_extension = file.filename.split(".")[-1].lower()

    if (file_extension != "pdf"):
        return HTTPException(status_code=400, detail="Invalid file type. Please upload a PDF file.")

    # Generate a unique id for the uploaded file
    document_id = str(uuid.uuid4())
    file_path = f"pdfs/{document_id}.pdf"

    # Save the uploaded PDF
    with open(file_path, "wb") as pdf_file:
        pdf_file.write(await file.read())

    # Converts and saves the document to JSON (excluding summary)
    document_dict = extract_document(file_path, document_id, file.filename)
    convert_document_to_json(document_dict)

    return HTTPException(status_code=200, detail=f"File uploaded successfully. Document ID: {document_id}")

# Returns a list of all documents in the jsons directory
@app.get('/documents')
async def documents():
    json_directory = Path("jsons")
    formatted_documents = []

    for file in json_directory.glob("*.json"):
        with open(file, "r") as json_file:
            json_data = json.load(json_file)

            document_info = {
                "id": json_data["id"],
                "name": json_data["name"]
            }

            formatted_documents.append(document_info)

    return formatted_documents

# Returns a speific document based on the provided document_id
@app.get('/documents/{document_id}')
async def get_document(document_id: uuid.UUID):
    json_file_path = Path(f"jsons/{document_id}.json")

    if not json_file_path.exists():
        return HTTPException(status_code=404, detail="Document not found.")

    with open(json_file_path, "r") as json_file:
        document_data = json.load(json_file)

    document_file_path = document_data["path"]

    return FileResponse(document_file_path, media_type="application/pdf", filename=document_data["name"])

# Creates a summary of a specific page in a document and updates its JSON
@app.post('/documents/{document_id}/summary/{page_number}')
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
@app.get('/documents/{document_id}/summary/{page_number}')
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