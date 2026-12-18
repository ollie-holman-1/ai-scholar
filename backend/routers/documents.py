from fastapi import APIRouter, UploadFile, HTTPException
from pathlib import Path
import json
import uuid
from services import *
from fastapi.responses import FileResponse

document_router = APIRouter()

# File Uploads
@document_router.post("/upload_pdf")

# To-do:
# 1) Proper file validation (check if it's a PDF)
# 2) Better logging
# 3) Change to upload_document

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
@document_router.get('/documents')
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
@document_router.get('/documents/{document_id}')
async def get_document(document_id: uuid.UUID):
    json_file_path = Path(f"jsons/{document_id}.json")

    if not json_file_path.exists():
        return HTTPException(status_code=404, detail="Document not found.")

    with open(json_file_path, "r") as json_file:
        document_data = json.load(json_file)

    document_file_path = document_data["path"]

    return FileResponse(document_file_path, media_type="application/pdf", filename=document_data["name"])
