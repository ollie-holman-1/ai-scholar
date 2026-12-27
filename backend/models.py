from pydantic import BaseModel

class Flashcard(BaseModel):
    question: str
    answer: str

# Syntax for optional parts
class FlashcardUpdate(BaseModel):
    question: str | None = None
    answer: str | None = None

class FlashcardList(BaseModel):
    flashcards: list[Flashcard]