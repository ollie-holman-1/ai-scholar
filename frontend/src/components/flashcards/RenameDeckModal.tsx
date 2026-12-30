import type { RefObject, SubmitEvent } from 'react';
import type { FlashcardDeck } from '../../types';
import { useState } from 'react';
import { renameFlashcardDeck } from '../../api/flashcards';

import '../../styles/components/Modal.css';

export default function RenameDeckModal({renameDeckModal, refreshFlashcardDecks, selectedDeck } : {renameDeckModal: RefObject<HTMLDialogElement | null>, refreshFlashcardDecks: () => Promise<void>, selectedDeck: FlashcardDeck | undefined}) {
    
    const [error, setError] = useState<string | null>(null);
    const [isRenaming, setIsRenaming] = useState(false);

    async function createDeck(event: SubmitEvent<HTMLFormElement>) {
        event.preventDefault();

        

        const form = event.currentTarget;
        const formData = new FormData(form);
        const deckName = formData.get("deckName");

        if (!selectedDeck?.id) {
            form.reset();
            setError("We encountered an error.");
            return;
        }

        const deckId = selectedDeck?.id

        if (typeof deckName !== "string" || !deckName.trim()) {
            setError("Please enter a deck name.");
            return;
        }

        setError(null);
        setIsRenaming(true);

        try {
            await renameFlashcardDeck(deckId, deckName.trim());
        } catch (error) {
            setError("Unable to rename deck. Please try again.");
            console.error(error);
            return;
        } finally {
            setIsRenaming(false);
        }

        form.reset();
        renameDeckModal?.current?.close()
        await refreshFlashcardDecks();
    }

    return (
        <dialog className="modal" ref={renameDeckModal}>
            <div className="modal-content">
                <div className="modal-top">
                    <h3 className="modal-title">Rename deck</h3>
                    <div className="modal-close-icon" onClick={() => {renameDeckModal?.current?.close()}}></div>
                </div>

                <div className="modal-middle">
                    <p className="modal-text">Change the name of your revision deck.</p>

                    <div className="modal-input">
                        <form onSubmit={createDeck}>
                            <fieldset disabled={isRenaming}>
                                <div className="form-section">
                                    <label>Deck Name</label>
                                    <input name="deckName" defaultValue={selectedDeck?.name} />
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
                                    <button type="button" className="action-button cancel-button" onClick={() => {renameDeckModal?.current?.close()}}>Cancel</button>
                                    <button type="submit" className="action-button">
                                        {isRenaming ? "Saving..." : "Save changes"}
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