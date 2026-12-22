// Documents 

export type Document = {
    id: string;
    name: string;
}

export type DocumentSelection = {
    document: Document;
    pageNumber: number;
}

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

export type StudyDeck = {
    id: number,
    name: string
    flashcards: Flashcard[]
}

export type UploadPDFProps = {
    onUploadSuccess: () => Promise<void>;
};