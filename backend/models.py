from pydantic import BaseModel

class Flashcard(BaseModel):
    question: str
    answer: str

class FlashcardList(BaseModel):
    flashcards: list[Flashcard]