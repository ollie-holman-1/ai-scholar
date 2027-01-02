from fastapi import APIRouter, UploadFile, HTTPException, Request
from pathlib import Path
import uuid
from services.extraction import extract_document
from fastapi.responses import FileResponse

from services.validation import validate_file
from services.conversion import convert_to_pdf
from services.indexing_queue import indexing_queue

document_router = APIRouter()

# File Uploads
@document_router.post("/upload_document")

# TODO:
# 1) Better logging

async def upload_document(file: UploadFile, request: Request):
    file_type = await validate_file(file)

    if file_type is None:
        raise HTTPException(status_code=400, detail="File type not supported")

    # Generate a unique id for the uploaded file
    document_id = str(uuid.uuid4())

    # Determines and constructs directory based on file_type
    directory = "pdfs" if file_type == "pdf" else "originals"
    file_path = f"{directory}/{document_id}.{file_type}"

    # Save the uploaded PDF
    with open(file_path, "wb") as pdf_file:
        pdf_file.write(await file.read())

    if file_type != 'pdf': 
        # Process file conversion here
        file_path = convert_to_pdf(file_path, "pdfs")

    db = request.app.state.db

    # Extracts key info from document
    document_dict = extract_document(file_path, document_id, file.filename, file_type)
   
    # Imports to db
    db.import_document(document_dict)

    # Queue document_id here for indexing
    indexing_queue.put(document_id)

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
