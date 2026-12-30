// TODO:
// Modal validation - preventing close, escape on generation

import type { ChangeEvent, RefObject, SubmitEvent } from 'react';
import { useEffect, useState } from 'react';

import { useNavigate } from 'react-router';

import type { FlashcardDeck, FlashcardTestOptions } from '../../types';
import { createFlashcardTest } from '../../api/flashcard_tests';
import { getFlashcardDecks } from '../../api/flashcards';

import { X } from 'lucide-react';

import '../../styles/components/Modal.css';


export default function CreateFlashcardTestModal({ref, initialDeckId} : {ref: RefObject<HTMLDialogElement | null>, initialDeckId?: number}) {
    
    const [flashcardDecks, setFlashcardDecks] = useState<FlashcardDeck[]>()

    // Stores the selected flashcard ids which will be sent to generate a test session
    // If opened from StudyDeck, already populated with ID of deck (below useEffect helps with that)
    const [selectedFlashcardIds, setSelectedFlashcardIds] = useState<number[]>(initialDeckId !== undefined ? [initialDeckId] : []);

    // As StudyDeck fetched by request, we make sure to run this after it is loaded
    useEffect(() => {
        if (initialDeckId !== undefined) {
            setSelectedFlashcardIds([initialDeckId]);
        }
    }, [initialDeckId]);

    const [isCreating, setIsCreating] = useState<boolean>(false);

    const [error, setError] = useState<string | null>(null);

    const navigate = useNavigate();

    // async function beginGenerateFlashcards(event: SubmitEvent<HTMLFormElement>) {
    //     event.preventDefault();

    //     const form = event.currentTarget;
    //     const formData = new FormData(form);

    //     const deckId = Number(formData.get("deckId"));
    //     const documentId = selectedPdf?.document.id;
    //     const pageNumber = selectedPdf?.pageNumber;
    //     const maxFlashcards = Number(formData.get("maxFlashcards"));

    //     if (
    //         !documentId ||
    //         !pageNumber ||
    //         !Number.isInteger(deckId) ||
    //         deckId <= 0 ||
    //         !Number.isInteger(maxFlashcards) ||
    //         maxFlashcards <= 0
    //     ) {
    //         setIsGenerating(false);
    //         setError('Please enter valid values.');
    //         return;
    //     }

    //     setIsGenerating(true);
    //     setError(null);

    //     try {
    //         await generateFlashcards(deckId, documentId, pageNumber, maxFlashcards);

    //         form.reset();
    //         ref?.current?.close()
    //     } catch (error) {
    //         setError("Unable to generate flashcards. Please try again.");
    //         console.error(error);
    //     } finally {
    //         setIsGenerating(false);
    //     }
    // }

    async function refreshFlashcardDecks() {
        const data = await getFlashcardDecks();
        setFlashcardDecks(data);
    }

    useEffect(() => {
        refreshFlashcardDecks();
    }, []);

    // Allows to select a flashcard deck
    function selectFlashcardDeck(event : ChangeEvent<HTMLSelectElement>) {
        const deckId = Number(event.currentTarget.value);

        if (!selectedFlashcardIds.includes(deckId)) {
            setSelectedFlashcardIds(previous => [...previous, deckId])
        }
    }

    // Removes a flashcard deck
    function deselectDeck(deckId: number) {
        setSelectedFlashcardIds(previous =>
            previous.filter(id => id !== deckId)
        );
    }

    // Creates a flashcard test
    async function handleCreateFlashcardTest(event: SubmitEvent<HTMLFormElement>) {
        event.preventDefault();

        setIsCreating(true);

        const form = event.currentTarget;
        const formData = new FormData(form);

        const questionCount = Number(formData.get("questionCount"));

        if (
            !questionCount ||
            !Number.isInteger(questionCount) ||
            questionCount <= 0
        ) {
            setIsCreating(false);
            setError('Please enter a valid question count.');
            return;
        }

        // Create an options type

        const options: FlashcardTestOptions = {
            question_count: questionCount
        };

        if (selectedFlashcardIds.length > 0) {
            options.deckId = selectedFlashcardIds;
        }

        try {
            const flashcard_test = await createFlashcardTest(options);

            console.log(flashcard_test);

            // Navigates to test page
            navigate(`/flashcard-test/${flashcard_test.session_id}`);
        } catch (error) {
            setError("Unable to create flashcard test session. Please try again.");
            console.error(error);
            setIsCreating(false);
        }
    }

    return (
        <dialog className="modal" ref={ref}>
            <div className="modal-content">
                <div className="modal-top">
                    <h3 className="modal-title">Test yourself</h3>
                    <div className="modal-close-icon icon" onClick={() => {ref?.current?.close()}}>
                        <X width={16} strokeWidth={1.75}/>
                    </div>
                </div>

                <div className="modal-middle">
                    <p className="modal-text">Test yourself from a selection of random flashcards</p>
                   
                    <div className="modal-input">
                        <form onSubmit={handleCreateFlashcardTest}>
                            <fieldset disabled={isCreating}>
                                <div className="form-section">
                                    <label>Select Decks</label>
                                    <select name="deckId" defaultValue="" required onChange={(event) => selectFlashcardDeck(event)}>
                                        <option disabled={true} value="">Select a flashcard deck</option>
                                        { flashcardDecks?.map((deck) => {
                                            return <option disabled={selectedFlashcardIds.includes(deck.id)} key={deck.id} value={deck.id}>{deck.name}</option>
                                        })}
                                    </select>

                                    <div className="selected-decks">
                                        { selectedFlashcardIds.map((selectedDeckId) => {
                                            return <div className="selected-deck" key={selectedDeckId}>
                                                        <X onClick={() => deselectDeck(selectedDeckId)} className="remove" width={12} strokeWidth={1} />

                                                        { flashcardDecks?.find(deck => deck.id == selectedDeckId)?.name }
                                                    </div>
                                        })}
                                    </div>

                                    <label className="section-detail">Please select the decks you would like to choose questions from. Leave blank for all.</label>
                                </div>

                                <div className="form-section">
                                    <label>Number of Questions</label>
                                    <input type="number" min={1} name="questionCount" placeholder="e.g 15" required />
                                    <label className="section-detail">Please choose the number of questions you would like.</label>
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
                                    <button type="submit" className="action-button" disabled={isCreating}>
                                        {isCreating ? "Waiting..." : "Start test"}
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