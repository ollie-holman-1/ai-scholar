from database import Database

database = Database("scholar.db")

# Adding flashcard deck
# database.add_flashcard_deck('test deck2')

# Getting all decks
# all_flashcard_decks = database.get_all_flashcard_decks();
# print(all_flashcard_decks[1]["name"])

# Adding flashcard
# database.add_flashcard(1, 'This is a test question', 'This is a test answer')

# Getting all flashcards from deck
# flashcards_from_deck = database.get_flashcards_from_deck(1)
# print(flashcards_from_deck)

# Adding a flashcard source
database.add_flashcard_source(2, 2)