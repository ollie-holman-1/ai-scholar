from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

import uuid

from main import *

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_methods=["*"],
    allow_headers=["*"],
)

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
