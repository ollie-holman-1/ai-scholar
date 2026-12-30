import type { RefObject, SubmitEvent } from 'react';
import type { Flashcard, FlashcardUpdate } from '../../types';
import { useState } from 'react';

import { editFlashcard } from '../../api/flashcards';

import '../../styles/components/Modal.css';


export default function EditFlashcardModal({editFlashcardModal, refreshStudyDeck, currentFlashcard } : {editFlashcardModal: RefObject<HTMLDialogElement | null>, refreshStudyDeck: () => Promise<void>, currentFlashcard: Flashcard | undefined}) {
    
    const [error, setError] = useState<string | null>(null);
    const [isEditing, setIsEditing] = useState(false);

    async function handleEditFlashcard(event: SubmitEvent<HTMLFormElement>) {
        event.preventDefault();

        if (!currentFlashcard) { return; }

        const form = event.currentTarget;
        const formData = new FormData(form);

        const flashcardQuestion = formData.get("flashcardQuestion");
        const flashcardAnswer = formData.get("flashcardAnswer");

        const changes: FlashcardUpdate = {};

        if (
            typeof flashcardQuestion === "string" &&
            flashcardQuestion.trim() &&
            flashcardQuestion !== currentFlashcard?.question
        ) {
            changes.question = flashcardQuestion.trim();
        }

        if (
            typeof flashcardAnswer === "string" &&
            flashcardAnswer.trim() &&
            flashcardAnswer !== currentFlashcard?.answer
        ) {
            changes.answer = flashcardAnswer.trim();
        }

        if (Object.keys(changes).length === 0) {
            setError("Please enter either a new question or answer.");
            return;
        }

        setError(null);
        setIsEditing(true);

        try {
            await editFlashcard(currentFlashcard.id, changes);
        } catch (error) {
            setError("Unable to edit flashcard. Please try again.");
            console.error(error);
            return;
        } finally {
            setIsEditing(false);
        }

        form.reset();
        editFlashcardModal?.current?.close()
        await refreshStudyDeck();
    }

    return (
        <dialog className="modal" ref={editFlashcardModal}>
            <div className="modal-content">
                <div className="modal-top">
                    <h3 className="modal-title">Edit flashcard</h3>
                    <div className="modal-close-icon" onClick={() => {editFlashcardModal?.current?.close()}}></div>
                </div>

                <div className="modal-middle">
                    <p className="modal-text">Update the question or answer of your flashcard.</p>

                    <div className="modal-input">
                        <form onSubmit={handleEditFlashcard}>
                            <fieldset disabled={isEditing}>
                                <div className="form-section">
                                    <label>Question</label>
                                    <textarea name="flashcardQuestion" defaultValue={currentFlashcard?.question}></textarea>
                                </div>

                                <div className="form-section">
                                    <label>Answer</label>
                                    <textarea name="flashcardAnswer" defaultValue={currentFlashcard?.answer}></textarea>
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
                                    <button type="button" className="action-button cancel-button" onClick={() => {editFlashcardModal?.current?.close()}}>Cancel</button>
                                    <button type="submit" className="action-button">
                                        {isEditing ? "Saving..." : "Save changes"}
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