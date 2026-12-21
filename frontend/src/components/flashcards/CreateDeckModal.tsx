import type { RefObject, SubmitEvent } from 'react';

export default function CreateDeckModal({dialogRef, getFlashcardDecks} : {dialogRef: RefObject<HTMLDialogElement | null>, getFlashcardDecks: () => Promise<void>}) {
    
    async function createDeck(event: SubmitEvent<HTMLFormElement>) {
        event.preventDefault();

        const form = event.currentTarget;
        const formData = new FormData(form);
        const deckName = formData.get("deckName");

        if (typeof deckName !== "string" || !deckName.trim()) {
            return;
        }

        const response = await fetch(
            `http://localhost:8000/flashcard-decks?name=${encodeURIComponent(deckName.trim())}`,
            {
                method: "POST"
            }
        );

        if (!response.ok) {
            throw new Error(`Error whilst creating flashcard deck. Status: ${response.status}`);
        }

        form.reset();
        dialogRef?.current?.close()
        await getFlashcardDecks();
    }

    return (
        <dialog className="modal" ref={dialogRef}>
            <div className="modal-content">
                <div className="modal-top">
                    <h3 className="modal-title">Create a new deck</h3>
                    <div className="modal-close-icon" onClick={() => {dialogRef?.current?.close()}}></div>
                </div>

                <div className="modal-middle">
                    <p className="modal-text">Organise your flashcards into a revision deck.</p>

                    <div className="modal-input">
                        <form onSubmit={createDeck}>
                            <label>Deck Name</label>
                            <input name="deckName" placeholder="e.g Linear Algebra" />

                            <div className="modal-action-buttons">
                                <button type="button" className="action-button cancel-button" onClick={() => {dialogRef?.current?.close()}}>Cancel</button>
                                <button type="submit" className="action-button">Create Deck</button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
            
        </dialog>
    )
}