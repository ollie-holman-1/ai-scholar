from .base import BaseDatabase

from .flashcards import FlashcardMixin
from .documents import DocumentMixin
from .summaries import SummaryMixin
from .flashcard_tests import FlashcardTestMixin
from .semantic_search import SemanticSearchMixin

class Database(
    BaseDatabase,
    DocumentMixin,
    SummaryMixin,
    FlashcardMixin,
    FlashcardTestMixin,
    SemanticSearchMixin
):
    def __init__(self, db_file):
        self.db_file = db_file
        self.create_tables()