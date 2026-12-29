// TODO:
// Fix markdown/latex styling and content glitches

import '../App.css';

import { useParams, NavLink } from 'react-router';
import { useState, useEffect } from 'react';

import { getFlashcardTest } from '../api/flashcard_tests.ts';
import type { TestFlashcard } from '../types.ts';

// import EditFlashcardModal from '../components/flashcards/EditFlashcardModal.tsx';
// import CreateFlashcardTestModal from '../components/flashcards/CreateFlashcardTestModal.tsx';

import { ArrowLeft, RotateCcw, ChevronLeft, ChevronRight } from 'lucide-react';

// Important markdown and latex libraries
import Markdown from 'react-markdown';
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css';

export default function FlashcardTest() {
    const sessionId = useParams().sessionId;

    const [selectedFlashcard, setSelectedFlashcard] = useState<number>(1)

    const [testFlashcards, setTestFlashcards] = useState<TestFlashcard[]>([]);

    const [isFlipped, setIsFlipped] = useState<boolean>(false);

    const flashcardCount = testFlashcards.length ?? 0;
    const currentFlashcard = testFlashcards[selectedFlashcard - 1];
    const progress = flashcardCount > 0 ? (selectedFlashcard / flashcardCount) * 100 : 0

    const flashcardText = isFlipped
        ? currentFlashcard?.answer
        : currentFlashcard?.question;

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

    async function loadTestFlashcards() {
        if (!sessionId) return;

        const data = await getFlashcardTest(sessionId);
        setTestFlashcards(data);
    }

    useEffect(() => {
        setIsFlipped(false);
        setSelectedFlashcard(1);

        loadTestFlashcards();
    }, [sessionId])

    return (
        <>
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
                        <h2 className="title">TEST HEADER</h2>
                    </div>
                </div>

                { flashcardCount > 0 ? (
                <>
                <div className="deck-progress">
                    <div className="deck-progress-details">
                        <p className="panel-subtitle">Test session</p>
                        <p className="flashcard-count">{selectedFlashcard} of {flashcardCount}</p>
                    </div>
                    <div className="progress-bar">
                        <div className="progress" style={{width: `${progress}%`}}></div>
                    </div>
                </div>

                <div className="flashcard" onClick={flipFlashcard}>
                    <div className="flashcard-top">
                        <span>{isFlipped ? "ANSWER" : "QUESTION"}</span>
                        
                    </div>

                    <div className="flashcard-middle">
                        <Markdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
                            { flashcardText }
                        </Markdown>
                    </div>

                    <div className="flashcard-bottom">
                        <RotateCcw width={15} strokeWidth={1.75} />
                        <span onClick={flipFlashcard}>Click to flip</span>
                    </div>
                </div>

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