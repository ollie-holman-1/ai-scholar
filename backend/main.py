from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 

from routers import documents, summaries

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(documents.document_router)
app.include_router(summaries.summary_router)
