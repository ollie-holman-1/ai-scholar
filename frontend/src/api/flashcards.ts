import apiRequest from './client.ts';
import type { Flashcard, CreatedFlashcardDeck, FlashcardDeck, StudyDeck } from '../types.ts';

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

export function getStudyDeckFromId(deckId: string) {
    const endpoint = `/flashcard-decks/${deckId}/flashcards`;
    return apiRequest<StudyDeck>(endpoint);
}

export function generateFlashcards(deckId: number, documentId: string, pageNumber: number, maxFlashcards: number) {
    const endpoint = `/flashcard-decks/${deckId}/flashcards/generate?document_id=${documentId}&page_number=${pageNumber}&maximum_flashcards=${maxFlashcards}`;
    const options = {method: "POST"};

    return apiRequest<Flashcard[]>(endpoint, options);
}