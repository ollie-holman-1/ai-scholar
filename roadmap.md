## Session 1: UI and usability improvements
- [ ] Introduce an icon library such as Lucide React
- [ ] Create a reusable loading spinner
- [ ] Add document viewer empty state
- [ ] Implement clarification loading and error states
- [ ] Prevent overlapping clarification streams
- [ ] Improve independent panel scrolling

## Session 2: Flashcard management
- [ ] Create new decks directly from the generation modal
- [ ] Offer a Study Deck action after generation
- [ ] Rename and delete decks
- [ ] Edit and delete individual flashcards
- [ ] Create flashcards manually
- [ ] Implement deck search

## Session 3: Flashcard testing and data collection
- [ ] Introduce a dedicated test mode
- [ ] Implement card shuffling
- [ ] Add correct and incorrect ratings
- [ ] Record individual review attempts in SQLite
- [ ] Display end-of-session results
- [ ] Allow users to retry incorrect cards

## Session 4: Saved clarifications
- [ ] Design the clarification database schema
- [ ] Implement explicit saving and deletion
- [ ] Associate clarifications with source documents and pages
- [ ] Display saved clarifications alongside documents
- [ ] Add source navigation
- [ ] Introduce New Clarification functionality

## Session 5: Conversational AI tutor
- [ ] Add a reply input beneath clarifications
- [ ] Support multi-turn conversation history
- [ ] Reuse existing streaming infrastructure
- [ ] Implement Explain Further and Simplify actions
- [ ] Support starting a new conversation
- [ ] Handle stream cancellation

## Session 6: Chunking and embeddings
- [ ] Research different document chunking strategies
- [ ] Design chunk storage and source relationships
- [ ] Implement an initial chunking algorithm
- [ ] Experiment with local embedding models
- [ ] Store embeddings
- [ ] Evaluate retrieval quality

## Session 7: Semantic search and RAG
- [ ] Implement similarity search
- [ ] Retrieve relevant chunks across documents
- [ ] Supply retrieved context to the tutor
- [ ] Introduce source citations
- [ ] Evaluate contextual answer accuracy