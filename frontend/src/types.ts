// Contains custom types for data validation 

// Documents 

export type Document = {
    id: string;
    name: string;
}

export type DocumentSelection = {
    document: Document;
    pageNumber: number;
}

export type UploadedDocumentResponse = {
    detail: string;
    document_id: string;
}

export type Summary = {
    cached: boolean;
    "page-summary": string
}

export type GeneratedSummary = Pick<Summary, "page-summary">

// Flashcards 

export type FlashcardDeck = {
    id: number;
    name: string;
    flashcard_count: number;
}

export type CreatedFlashcardDeck = Pick<FlashcardDeck, "id" | "name">

export type Flashcard = {
    id: number;
    flashcard_deck_id: number,
    question: string,
    answer: string 
}

// Stores flashcard updates
export type FlashcardUpdate = Partial<Pick<Flashcard, "question" | "answer">>;

export type StudyDeck = {
    id: number,
    name: string
    flashcards: Flashcard[]
}

export type UploadDocumentProps = {
    onUploadSuccess: () => Promise<void>;
};

// Clarifications 

export type Clarification = {
    text: string
}

// Flashcard Test

export type FlashcardTestOptions = {
    deckId?: number[];
    question_count: number;
}

export type FlashcardTest = {
    session_id: string;
    flashcards: Flashcard[];
}

export type TestFlashcard = Flashcard & {
    session_id: string;
    flashcard_id: number;
    position: number;
    result: 0 | 1 | null;
    response_time_ms: number | null;
    answered_at: string | null;
};

export type FlashcardTestResult = {
    result: boolean;
    response_time_ms: number;
};