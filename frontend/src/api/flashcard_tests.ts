import apiRequest from './client.ts';
import type { FlashcardTestOptions, FlashcardTest, TestFlashcard, FlashcardTestResult } from '../types.ts';

// Creates a flashcard test
// Returns a randomly seleted number of flashcards from the deckIds provided as well as a session id
export function createFlashcardTest(flashcard_options: FlashcardTestOptions) {
    const endpoint = "/flashcard-test";
    const options = {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(flashcard_options)
    }

    return apiRequest<FlashcardTest>(endpoint, options);
}

export function getFlashcardTest(sessionId: string) {
    const endpoint = `/flashcard-test/${sessionId}`
    return apiRequest<TestFlashcard[]>(endpoint);
}

export function submitFlashcardTestResult(session_id: string, flashcard_id: number, result: FlashcardTestResult) {
    const endpoint = `/flashcard-test/${session_id}/flashcards/${flashcard_id}`;

    const options = {
        method: "PATCH",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(result)
    }

    return apiRequest<number>(endpoint, options);
}

// export function completeFlashcardTestResult(session_id: string) {
//     const endpoint = `/flashcard-test/${session_id}`;
//     const options = { method: "PATCH "};

//     return apiRequest<number>(endpoint, options);
// }

// export function createFlashcardDeck(name: string) {
//     const deckName = encodeURIComponent(name.trim());

//     const endpoint = `/flashcard-decks?name=${deckName}`;
//     const options = {method: "POST"};

//     return apiRequest<CreatedFlashcardDeck>(endpoint, options);
// }

// export function deleteFlashcardDeck(deckId: number) {
//     const endpoint = `/flashcard-decks/${deckId}/flashcards`;
//     const options = {method: "DELETE"};

//     return apiRequest<number>(endpoint, options);
// }

// export function renameFlashcardDeck(deckId: number, name: string) {
//     const endpoint = `/flashcard-decks/${deckId}/flashcards?name=${name}`;
//     const options = {method: "PATCH" };

//     return apiRequest<number>(endpoint, options);
// }

// export function editFlashcard(flashcardId: number, changes: FlashcardUpdate) {
//     const endpoint = `/flashcards/${flashcardId}`;

//     // Passes the updated headers over the request body
//     const options = {
//         method: "PATCH",
//         headers: {
//             "Content-Type": "application/json"
//         },
//         body: JSON.stringify(changes)
//     };

//     return apiRequest<number>(endpoint, options);
// }

// export function deleteFlashcard(flashcardId: number) {
//     const endpoint = `/flashcards/${flashcardId}`;
//     const options = {method: "DELETE"};

//     return apiRequest<number>(endpoint, options);
// }

// export function getStudyDeckFromId(deckId: string) {
//     const endpoint = `/flashcard-decks/${deckId}/flashcards`;
//     return apiRequest<StudyDeck>(endpoint);
// }

// export function generateFlashcards(deckId: number, documentId: string, pageNumber: number, maxFlashcards: number) {
//     const endpoint = `/flashcard-decks/${deckId}/flashcards/generate?document_id=${documentId}&page_number=${pageNumber}&maximum_flashcards=${maxFlashcards}`;
//     const options = {method: "POST"};

//     return apiRequest<Flashcard[]>(endpoint, options);
// }