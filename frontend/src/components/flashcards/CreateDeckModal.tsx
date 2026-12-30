import type { RefObject, SubmitEvent } from 'react';
import { useState } from 'react';
import { createFlashcardDeck } from '../../api/flashcards';

import '../../styles/components/Modal.css';

export default function CreateDeckModal({createDeckModal, refreshFlashcardDecks} : {createDeckModal: RefObject<HTMLDialogElement | null>, refreshFlashcardDecks: () => Promise<void>}) {
    
    const [error, setError] = useState<string | null>(null);
    const [isCreating, setIsCreating] = useState(false);

    async function createDeck(event: SubmitEvent<HTMLFormElement>) {
        event.preventDefault();

        const form = event.currentTarget;
        const formData = new FormData(form);
        const deckName = formData.get("deckName");

        if (typeof deckName !== "string" || !deckName.trim()) {
            setError("Please enter a deck name.");
            return;
        }

        setError(null);
        setIsCreating(true);

        try {
            await createFlashcardDeck(deckName.trim());
        } catch (error) {
            setError("Unable to create deck. Please try again.");
            console.error(error);
            return;
        } finally {
            setIsCreating(false);
        }

        form.reset();
        createDeckModal?.current?.close()
        await refreshFlashcardDecks();
    }

    return (
        <dialog className="modal" ref={createDeckModal}>
            <div className="modal-content">
                <div className="modal-top">
                    <h3 className="modal-title">Create a new deck</h3>
                    <div className="modal-close-icon" onClick={() => {createDeckModal?.current?.close()}}></div>
                </div>

                <div className="modal-middle">
                    <p className="modal-text">Organise your flashcards into a revision deck.</p>

                    <div className="modal-input">
                        <form onSubmit={createDeck}>
                            <fieldset disabled={isCreating}>
                                <div className="form-section">
                                    <label>Deck Name</label>
                                    <input name="deckName" placeholder="e.g Linear Algebra" />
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
                                    <button type="button" className="action-button cancel-button" onClick={() => {createDeckModal?.current?.close()}}>Cancel</button>
                                    <button type="submit" className="action-button">
                                        {isCreating ? "Creating..." : "Create Deck"}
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