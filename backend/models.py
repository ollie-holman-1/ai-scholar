from pydantic import BaseModel, Field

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