from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 

from routers import documents, summaries, flashcards, clarifications, flashcard_tests

from database import Database

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# A state allows the database to be accessible to routers
app.state.db = Database("scholar.db")

# Register routers
app.include_router(documents.document_router)
app.include_router(summaries.summary_router)
app.include_router(flashcards.flashcard_router)
app.include_router(clarifications.clarification_router)
app.include_router(flashcard_tests.flashcard_tests_router)
