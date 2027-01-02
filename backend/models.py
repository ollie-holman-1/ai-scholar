from pydantic import BaseModel, Field
from typing import Literal

# Flashcards

class Flashcard(BaseModel):
    question: str
    answer: str

# Syntax for optional parts
class FlashcardUpdate(BaseModel):
    question: str | None = None
    answer: str | None = None

class FlashcardList(BaseModel):
    flashcards: list[Flashcard]

# Flashcard Testing

class FlashcardTestOptions(BaseModel):
    deckId: list[int] | None = Field(default=None, min_length=1)
    question_count: int = Field(gt=0)

# Stores a flashcard test result to be uploaded
class FlashcardTestResult(BaseModel):
    result: bool
    response_time_ms: int = Field(ge=0)

# Semantic Search

class Chunk(BaseModel):
    page_id: int
    position: int
    text: str
    embedding_id: int

class Embedding(BaseModel):
    model: str
    vector: list[float]
    content_hash: str

IndexStatus = Literal["pending", "indexing", "indexed", "failed"]