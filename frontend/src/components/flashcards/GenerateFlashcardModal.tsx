import type { RefObject, SubmitEvent } from 'react';
import { useEffect, useState } from 'react';

import type { FlashcardDeck, DocumentSelection } from '../../types';

// Check to make sure there is a page selected before showing selected pdf 
// Turn api calls into some helpers to avoid repetition

export default function GenerateFlashcardModal({ref, selectedPdf} : {ref: RefObject<HTMLDialogElement | null>, selectedPdf: DocumentSelection | null}) {
    
    const [flashcardDecks, setFlashcardDecks] = useState<FlashcardDeck[]>()
    const [isGenerating, setIsGenerating] = useState<boolean>(false);

    async function generateFlashcards(event: SubmitEvent<HTMLFormElement>) {
        setIsGenerating(true);

        event.preventDefault();

        const form = event.currentTarget;
        const formData = new FormData(form);

        const deckId = formData.get("deckId");
        const maxFlashcards = formData.get("maxFlashcards");
        const documentId = selectedPdf?.document.id;
        const pageNumber = selectedPdf?.pageNumber;

        // Add proper validation 

        try {
            const response = await fetch(
                `http://localhost:8000/flashcard-decks/${deckId}/flashcards/generate?document_id=${documentId}&page_number=${pageNumber}&maximum_flashcards=${maxFlashcards}`,
                {
                    method: "POST"
                }
            );

            if (!response.ok) {
                throw new Error(`Error whilst generating flashcard. Status: ${response.status}`);
            }

            const data = await response.json()
            console.log(data);

            form.reset();
            ref?.current?.close()
        } finally {
            setIsGenerating(false);
        }
    }

    async function getFlashcardDecks() {
        const response = await fetch('http://localhost:8000/all-flashcard-decks');
        const data = await response.json()
        setFlashcardDecks(data)
      }
    
    useEffect(() => {
        getFlashcardDecks()
    }, [])

    return (
        <dialog className="modal" ref={ref}>
            <div className="modal-content">
                <div className="modal-top">
                    <h3 className="modal-title">Generate flashcards</h3>
                    <div className="modal-close-icon" onClick={() => {ref?.current?.close()}}></div>
                </div>

                <div className="modal-middle">
                    <p className="modal-text">Generate revision material from your document.</p>

                    { isGenerating ? (
                    <p>Generating...</p>
                    ) : (
                    <div className="modal-input">
                        <form onSubmit={generateFlashcards}>
                            <div className="form-section">
                                <label>Source Material</label>
                                <div className="selected-page">
                                    <div className="selected-page-icon"></div>
                                    <div className="selected-page-details">
                                        <span className="selected-page-title">{selectedPdf?.document.name}</span>
                                        <span className="selected-page-number">Current Page - Page {selectedPdf?.pageNumber}</span>
                                    </div>
                                </div>
                            </div>

                            <div className="form-section">
                                <label>Destination Deck</label>
                                <select name="deckId">
                                    <option disabled>Select a flashcard deck</option>
                                    { flashcardDecks?.map((deck) => {
                                        return <option key={deck.id} value={deck.id}>{deck.name}</option>
                                    })}
                                </select>
                            </div>

                            <div className="form-section">
                                <label>Maximum Flashcards</label>
                                <input name="maxFlashcards" placeholder="e.g 5" />
                                <label className="section-detail">AI may generate fewer cards depending on the content.</label>
                            </div>
                            
                            <div className="modal-action-buttons">
                                <button type="button" className="action-button cancel-button" onClick={() => {ref?.current?.close()}}>Cancel</button>
                                <button type="submit" className="action-button" disabled={isGenerating}>
                                    {isGenerating ? "Generating..." : "Generate"}
                                </button>
                            </div>
                        </form>
                    </div>
                     )}
                </div>
            </div>
            
        </dialog>
    )
}