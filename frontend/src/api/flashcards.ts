import apiRequest from './client.ts';
import type { Flashcard, CreatedFlashcardDeck, FlashcardDeck, StudyDeck, FlashcardUpdate } from '../types.ts';

export function getFlashcardDecks() {
    const endpoint = "/all-flashcard-decks"
    return apiRequest<FlashcardDeck[]>(endpoint);
}

export function createFlashcardDeck(name: string) {
    const deckName = encodeURIComponent(name.trim());

    const endpoint = `/flashcard-decks?name=${deckName}`;
    const options = {method: "POST"};

    return apiRequest<CreatedFlashcardDeck>(endpoint, options);
}

export function deleteFlashcardDeck(deckId: number) {
    const endpoint = `/flashcard-decks/${deckId}/flashcards`;
    const options = {method: "DELETE"};

    return apiRequest<number>(endpoint, options);
}

export function renameFlashcardDeck(deckId: number, name: string) {
    const endpoint = `/flashcard-decks/${deckId}/flashcards?name=${name}`;
    const options = {method: "PATCH" };

    return apiRequest<number>(endpoint, options);
}

export function editFlashcard(flashcardId: number, changes: FlashcardUpdate) {
    const endpoint = `/flashcards/${flashcardId}`;

    // Passes the updated headers over the request body
    const options = {
        method: "PATCH",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(changes)
    };

    return apiRequest<number>(endpoint, options);
}

export function deleteFlashcard(flashcardId: number) {
    const endpoint = `/flashcards/${flashcardId}`;
    const options = {method: "DELETE"};

    return apiRequest<number>(endpoint, options);
}

export function getStudyDeckFromId(deckId: string) {
    const endpoint = `/flashcard-decks/${deckId}/flashcards`;
    return apiRequest<StudyDeck>(endpoint);
}

export function generateFlashcards(deckId: number, documentId: string, pageNumber: number, maxFlashcards: number) {
    const endpoint = `/flashcard-decks/${deckId}/flashcards/generate?document_id=${documentId}&page_number=${pageNumber}&maximum_flashcards=${maxFlashcards}`;
    const options = {method: "POST"};

    return apiRequest<Flashcard[]>(endpoint, options);
}