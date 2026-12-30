
import '../styles/pages/StudyDeck.css';

import { useParams, NavLink } from 'react-router';
import { useState, useEffect, type MouseEvent, useRef } from 'react';

import { getStudyDeckFromId, deleteFlashcard } from '../api/flashcards.ts';
import type { StudyDeck } from '../types.ts';

import EditFlashcardModal from '../components/flashcards/EditFlashcardModal.tsx';
import CreateFlashcardTestModal from '../components/flashcards/CreateFlashcardTestModal.tsx';
import Flashcard from '../components/flashcards/Flashcard.tsx';

import { ArrowLeft, PlayCircle, Shuffle, ChevronLeft, ChevronRight, Trash, Pencil } from 'lucide-react';

export default function StudyDeck() {
    const deckId = useParams().deckId;

    const [studyDeck, setStudyDeck] = useState<StudyDeck>();
    const [selectedFlashcard, setSelectedFlashcard] = useState<number>(1)

    const [isFlipped, setIsFlipped] = useState<boolean>(false);

    const flashcardCount = studyDeck?.flashcards.length ?? 0;
    const currentFlashcard = studyDeck?.flashcards[selectedFlashcard - 1];
    const progress = flashcardCount > 0 ? (selectedFlashcard / flashcardCount) * 100 : 0

    // Edit flashcard modal
    const editFlashcardModal = useRef<HTMLDialogElement>(null);
    const createFlashcardTestModal = useRef<HTMLDialogElement>(null);

    function prevFlashcard() {
        if ((selectedFlashcard) > 1) {
            setSelectedFlashcard(selectedFlashcard - 1)
            setIsFlipped(false);
        }
    }

    function nextFlashcard() {
        if ((selectedFlashcard) < flashcardCount) {
            setSelectedFlashcard(selectedFlashcard + 1)
            setIsFlipped(false);
        }
    }

    function flipFlashcard() {
        setIsFlipped(previous => !previous);
    }

    // Fisher–Yates shuffle from Wiki
    function shuffleDeck() {
        if (!studyDeck) { return; }

        const shuffledFlashcards = [...studyDeck.flashcards];

        function randomIntFromInterval(min : number, max : number) { // min and max included 
            return Math.floor(Math.random() * (max - min + 1) + min);
        }

        for (let i = 0; i < shuffledFlashcards.length; i++) {
            let j = randomIntFromInterval(0, i);

            let tmpVal = shuffledFlashcards[i];
            shuffledFlashcards[i] = shuffledFlashcards[j];
            shuffledFlashcards[j] = tmpVal
        }

        setStudyDeck({
            ...studyDeck,
            flashcards: shuffledFlashcards
        });

        setSelectedFlashcard(1);
        setIsFlipped(false);
    }

    // Delete flashcard

    async function handleDeleteFlashcard(event: MouseEvent<HTMLButtonElement>) {
        event.stopPropagation(); // prevents flashcard flip

        if (!currentFlashcard) { return; }

        try {
            const has_deleted = await deleteFlashcard(currentFlashcard?.id);
    
            if (has_deleted == 1) {
                loadStudyDeck();
            }
        } catch (error) {
            console.error(`Unable to delete deck with error ${error}`);
            return;
        }
    }

    // Edit flashcard

    function handleEditFlashcard(event: MouseEvent<HTMLButtonElement>) {
        event.stopPropagation();

        editFlashcardModal.current?.showModal()
    }

    async function loadStudyDeck() {
        if (!deckId) return;

        const data = await getStudyDeckFromId(deckId);
        setStudyDeck(data);
    }

    useEffect(() => {
        setIsFlipped(false);
        setSelectedFlashcard(1);

        loadStudyDeck();
    }, [deckId])

    return (
        <>
        <CreateFlashcardTestModal ref={createFlashcardTestModal} initialDeckId={studyDeck?.id}/>
        <EditFlashcardModal editFlashcardModal={editFlashcardModal} refreshStudyDeck={loadStudyDeck} currentFlashcard={currentFlashcard} />

        

        <div className="page-container">
            <div className="content">
                <div className="navigation-links">
                    <NavLink to="/flashcards" className="back-link">
                        <ArrowLeft width={18} strokeWidth={1.75}/>
                        All decks
                    </NavLink>
                </div>

                <div className="header">
                    <div className="titles">
                        <h2 className="title">{studyDeck?.name}</h2>
                    </div>
                </div>

                <div className="flashcard-actions">
                    <button className="action-button" onClick={() => createFlashcardTestModal.current?.showModal()}>
                        <PlayCircle width={18} strokeWidth={1.75} />
                        Test Yourself
                    </button>

                    <button className="action-button shuffle-button" onClick={shuffleDeck}>
                        <Shuffle width={18} strokeWidth={1.75} />
                        Shuffle
                    </button>
                </div>

                { flashcardCount > 0 ? (
                <>
                <div className="deck-progress">
                    <div className="deck-progress-details">
                        <p className="panel-subtitle">Study session</p>
                        <p className="flashcard-count">{selectedFlashcard} of {flashcardCount}</p>
                    </div>
                    <div className="progress-bar">
                        <div className="progress" style={{width: `${progress}%`}}></div>
                    </div>
                </div>

                <Flashcard flashcard={currentFlashcard} isFlipped={isFlipped} onFlip={flipFlashcard}>
                    <div className="flashcard-options">
                        <button onClick={handleDeleteFlashcard}>
                            <Trash width={22} strokeWidth={.75} />
                        </button>
                        <button onClick={handleEditFlashcard}>
                            <Pencil width={22} strokeWidth={.75} />
                        </button>
                    </div> 
                </Flashcard>

                <div className="flashcard-navigation">
                    <button onClick={prevFlashcard} disabled={ selectedFlashcard == 1 }>
                        <ChevronLeft width={22} strokeWidth={2} />
                    </button>
                    <span>{selectedFlashcard} / {flashcardCount}</span>
                    <button onClick={nextFlashcard} disabled={ selectedFlashcard == flashcardCount }>
                        <ChevronRight width={22} strokeWidth={2} />
                    </button>
                </div>
                </>
                 ) : (
                    <p>No Flashcards in this deck.</p>
                 )}
            </div>
        </div>
        </>
    )
}