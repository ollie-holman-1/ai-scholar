// TODO:
// Modal validation - preventing close, escape on generation

import type { RefObject, SubmitEvent } from 'react';
import { useEffect, useState } from 'react';

import '../../styles/components/Modal.css';

import type { FlashcardDeck, DocumentSelection } from '../../types';
import { generateFlashcards, getFlashcardDecks } from '../../api/flashcards';

import { FileText, X } from 'lucide-react';


export default function GenerateFlashcardModal({ref, selectedPdf} : {ref: RefObject<HTMLDialogElement | null>, selectedPdf: DocumentSelection | null}) {
    
    const [flashcardDecks, setFlashcardDecks] = useState<FlashcardDeck[]>()
    const [isGenerating, setIsGenerating] = useState<boolean>(false);

    const [error, setError] = useState<string | null>(null);

    async function beginGenerateFlashcards(event: SubmitEvent<HTMLFormElement>) {
        event.preventDefault();

        const form = event.currentTarget;
        const formData = new FormData(form);

        const deckId = Number(formData.get("deckId"));
        const documentId = selectedPdf?.document.id;
        const pageNumber = selectedPdf?.pageNumber;
        const maxFlashcards = Number(formData.get("maxFlashcards"));

        if (
            !documentId ||
            !pageNumber ||
            !Number.isInteger(deckId) ||
            deckId <= 0 ||
            !Number.isInteger(maxFlashcards) ||
            maxFlashcards <= 0
        ) {
            setIsGenerating(false);
            setError('Please enter valid values.');
            return;
        }

        setIsGenerating(true);
        setError(null);

        try {
            await generateFlashcards(deckId, documentId, pageNumber, maxFlashcards);

            form.reset();
            ref?.current?.close()
        } catch (error) {
            setError("Unable to generate flashcards. Please try again.");
            console.error(error);
        } finally {
            setIsGenerating(false);
        }
    }

    async function refreshFlashcardDecks() {
        const data = await getFlashcardDecks();
        setFlashcardDecks(data);
    }

    useEffect(() => {
        refreshFlashcardDecks();
    }, []);

    return (
        <dialog className="modal" ref={ref}>
            <div className="modal-content">
                <div className="modal-top">
                    <h3 className="modal-title">Generate flashcards</h3>
                    <div className="modal-close-icon icon" onClick={() => {ref?.current?.close()}}>
                        <X width={16} strokeWidth={1.75}/>
                    </div>
                </div>

                <div className="modal-middle">
                    <p className="modal-text">Generate revision material from your document.</p>
                   
                    <div className="modal-input">
                        <form onSubmit={beginGenerateFlashcards}>
                            <fieldset disabled={isGenerating}>
                                <div className="form-section">
                                    <label>Source Material</label>
                                    <div className="selected-page">
                                        <div className="selected-page-icon">
                                            <FileText width={18} strokeWidth={1.75}/>
                                        </div>
                                        <div className="selected-page-details">
                                            <span className="selected-page-title">{selectedPdf?.document.name}</span>
                                            <span className="selected-page-number">Current Page - Page {selectedPdf?.pageNumber}</span>
                                        </div>
                                    </div>
                                </div>

                                <div className="form-section">
                                    <label>Destination Deck</label>
                                    <select name="deckId" defaultValue="" required>
                                        <option disabled>Select a flashcard deck</option>
                                        { flashcardDecks?.map((deck) => {
                                            return <option key={deck.id} value={deck.id}>{deck.name}</option>
                                        })}
                                    </select>
                                </div>

                                <div className="form-section">
                                    <label>Maximum Flashcards</label>
                                    <input type="number" min={1} name="maxFlashcards" placeholder="e.g 5" required />
                                    <label className="section-detail">AI may generate fewer cards depending on the content.</label>
                                </div>

                                { error && (
                                <div className="modal-error" role="alert">
                                    <div className="modal-error-icon"></div>
                                    <div className="modal-error-text">
                                        { error }
                                    </div>
                                </div>
                                )}
                                   
                                <div className="modal-action-buttons">
                                    <button type="button" className="action-button cancel-button" onClick={() => {ref?.current?.close()}}>Cancel</button>
                                    <button type="submit" className="action-button" disabled={isGenerating}>
                                        {isGenerating ? "Generating..." : "Generate"}
                                    </button>
                                </div>
                            </fieldset>
                        </form>
                    </div>
                </div>
            </div>
            
        </dialog>
    )
}