import '../App.css';

import { useParams, NavLink } from 'react-router';

import { useState, useEffect } from 'react';

import type { StudyDeck } from '../types.ts';

// Important markdown and latex libraries
import Markdown from 'react-markdown';
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css';

export default function StudyDeck() {
    const deckId = useParams().deckId;

    const [studyDeck, setStudyDeck] = useState<StudyDeck>();
    const [selectedFlashcard, setSelectedFlashcard] = useState<number>(1)

    // Handles Flashcard Flipping Logic
    const [isFlipped, setIsFlipped] = useState<boolean>(false);

    const flashcardCount = studyDeck?.flashcards.length ?? 0;

    const currentFlashcard = studyDeck?.flashcards[selectedFlashcard - 1];

    const progress = flashcardCount > 0 ? (selectedFlashcard / flashcardCount) * 100 : 0

    const flashcardText = isFlipped
        ? currentFlashcard?.answer
        : currentFlashcard?.question;

    async function getStudyDeckFromId() {
        const response = await fetch(`http://localhost:8000/flashcard-decks/${deckId}/flashcards`);

        if (!response.ok) {
            throw new Error(`Error whilst fetching StudyDeck. Status: ${response.status}`);
        }

        const data = await response.json();
        setStudyDeck(data);
    }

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

    useEffect(() => {
        setIsFlipped(false);
        setSelectedFlashcard(1);
        getStudyDeckFromId();
    }, [deckId])


    return (
        <div className="page-container">
            <div className="content">
                <div className="navigation-links">
                    <NavLink to="/flashcards">
                        All decks
                    </NavLink>
                </div>

                <div className="header">
                    <div className="titles">
                        <h2 className="title">{studyDeck?.name}</h2>
                    </div>
                </div>

                { flashcardCount > 0 ? (
                <>
                <div className="deck-progress">
                    <div className="deck-progress-details">
                        <p>Study session</p>
                        <p className="flashcard-count">{selectedFlashcard} of {flashcardCount}</p>
                    </div>
                    <div className="progress-bar">
                        <div className="progress" style={{width: `${progress}%`}}></div>
                    </div>
                </div>

                <div className="flashcard">
                    <div className="flashcard-top">
                        <span>{isFlipped ? "ANSWER" : "QUESTION"}</span>
                    </div>

                    <div className="flashcard-middle">
                        <Markdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
                            { flashcardText }
                        </Markdown>
                    </div>

                    <div className="flashcard-bottom">
                        <span onClick={flipFlashcard}>Click to flip</span>
                    </div>
                </div>

                <div className="flashcard-navigation">
                    <button onClick={prevFlashcard}>Back</button>
                    <span>{selectedFlashcard} / {flashcardCount}</span>
                    <button onClick={nextFlashcard}>Next</button>
                </div>
                </>
                 ) : (
                    <p>No Flashcards in this deck.</p>
                 )}
            </div>
        </div>
    )
}