from fastapi import APIRouter, UploadFile, HTTPException, Request
from pathlib import Path
import uuid
from services.extraction import extract_document
from fastapi.responses import FileResponse

document_router = APIRouter()

# File Uploads
@document_router.post("/upload_document")

# To-do:
# 1) Proper file validation (check if it's a PDF)
# 2) Better logging
# 3) Change to upload_document

async def upload_document(file: UploadFile, request: Request):
    # Rough check to see if PDF based on extension
    file_extension = file.filename.split(".")[-1].lower()

    if (file_extension != "pdf"):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a PDF file.")

    # Generate a unique id for the uploaded file
    document_id = str(uuid.uuid4())
    file_path = f"pdfs/{document_id}.pdf"

    # Save the uploaded PDF
    with open(file_path, "wb") as pdf_file:
        pdf_file.write(await file.read())

    # Hardcoded PDF for now
    db = request.app.state.db

    # Extracts key info from document
    document_dict = extract_document(file_path, document_id, file.filename)
   
    # Imports to db
    db.import_document(document_dict)

    return {
        "detail": "File uploaded successfully",
        "document_id": document_id
    }


# Returns a list of all documents in the jsons directory
@document_router.get('/documents')
async def documents(request: Request):
    formatted_documents = []

    db = request.app.state.db

    documents = db.get_all_documents()

    for document in documents:
        formatted_documents.append({
            'id': document["id"],
            'name': document["name"]
        })

    return formatted_documents

# Returns a speific document based on the provided document_id
@document_router.get('/documents/{document_id}')
async def get_document(document_id: uuid.UUID, request: Request):
    db = request.app.state.db

    document = db.get_document(document_id)

    if document is None:
        raise HTTPException(status_code=404, detail='File not found')

    document_file_path = document["path"]

    return FileResponse(document_file_path, media_type="application/pdf", filename=document["name"])
