// TODO:
// Fix markdown/latex styling and content glitches

import '../App.css';

import { useParams, NavLink } from 'react-router';
import { useState, useEffect, useRef } from 'react';

import { getFlashcardTest, submitFlashcardTestResult } from '../api/flashcard_tests.ts';
import type { TestFlashcard, FlashcardTestResult } from '../types.ts';

import { ArrowLeft, RotateCcw, CheckCircle2, XCircle } from 'lucide-react';

// Important markdown and latex libraries
import Markdown from 'react-markdown';
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css';
import FlashcardTestResults from '../components/flashcards/FlashcardTestResults.tsx';

export default function FlashcardTest() {
    const sessionId = useParams().sessionId;
    
    const [selectedFlashcard, setSelectedFlashcard] = useState<number>(1)

    const [testFlashcards, setTestFlashcards] = useState<TestFlashcard[]>([]);

    const [isFlipped, setIsFlipped] = useState<boolean>(false);
    const [isUploadingResult, setIsUploadingResult] = useState<boolean>(false);
    const [allAnswered, setAllAnswered] = useState<boolean>(false);

    // Tracks time it takes to answer a question
    const startTime = useRef<number>(0);
    const responseTime = useRef<number | null>(null);

    const flashcardCount = testFlashcards.length;
    const currentFlashcard = testFlashcards[selectedFlashcard - 1];
    const progress = flashcardCount > 0 ? (selectedFlashcard / flashcardCount) * 100 : 0

    // Flashcard Settings
    const flashcardText = isFlipped
        ? currentFlashcard?.answer
        : currentFlashcard?.question;

    function nextFlashcard() {
        if ((selectedFlashcard) < flashcardCount) {
            setSelectedFlashcard(selectedFlashcard + 1)
            setIsFlipped(false);
        }
    }

    function flipFlashcard() {
        setIsFlipped(previous => !previous);

        // Stores the response time on flashcard flip, on the FIRST flip
        // Prevents exploitation
        if (responseTime.current === null) {
            responseTime.current = Math.round(
                performance.now() - startTime.current
            );
        }
    }

    // Loads the test flashcards
    async function loadTestFlashcards() {
        if (!sessionId) return;

        const data = await getFlashcardTest(sessionId);
        setTestFlashcards(data);

        // Sets the first flashcard to the first flashcard that is answered
        // Allows for tests to be paused and resumed
        const firstUnansweredIndex = data.findIndex(
            flashcard => flashcard.result === null
        );

        if (firstUnansweredIndex == -1) {
            setAllAnswered(true);
            return;
        }

        setSelectedFlashcard(firstUnansweredIndex + 1);
    }

    useEffect(() => {
        setIsFlipped(false);
        setSelectedFlashcard(1);

        loadTestFlashcards();
    }, [sessionId])

    // Resets the timer when the currentFlashcard changes
    useEffect(() => {
        if (!currentFlashcard) return;

        startTime.current = performance.now();
        responseTime.current = null;
    }, [currentFlashcard?.id]);

    // Upload the test results
    async function handleTestResult(result: boolean) {
        if (!sessionId || !currentFlashcard || responseTime.current == null) return;

        setIsUploadingResult(true);

        const selectedFlashcardId = currentFlashcard.id;

        const testResult : FlashcardTestResult = {
            result: result,
            response_time_ms: responseTime.current
        }

        try {
            const response = await submitFlashcardTestResult(sessionId, selectedFlashcardId, testResult)

            if (response === 1) {
                // Updates the Test Flashcards with the result data, useful for result screen.
                setTestFlashcards(previous =>
                    previous.map(flashcard =>
                        flashcard.id === selectedFlashcardId
                            ? {
                                ...flashcard,
                                result: testResult.result ? 1 : 0,
                                response_time_ms: testResult.response_time_ms
                            }
                            : flashcard
                    )
                );

                // Checks if all questions are completed
                if (selectedFlashcard === testFlashcards.length) {
                    setAllAnswered(true);
                } else {
                    nextFlashcard();
                }
            }
        } catch (error) {
            console.error("Error whilst submitting flashcard test result " + error);
        } finally {
            setIsUploadingResult(false);
        }
    }

    return (
        <>
        <div className="page-container">
            <div className="content">
                <div className="navigation-links">
                    <NavLink to="/flashcards" className="back-link">
                        <ArrowLeft width={18} strokeWidth={1.75}/>
                        Quit test 
                    </NavLink>
                </div>

                { !allAnswered ? (
                <>
                <div className="header">
                    <div className="titles">
                        <h2 className="title">Test your knowledge</h2>
                    </div>
                </div>

                
                <div className="deck-progress">
                    <div className="deck-progress-details">
                        <p className="panel-subtitle">Your progress</p>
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
                        <span>Click to flip</span>
                    </div>
                </div>

                <div className="flashcard-navigation answer-buttons">
                    <button className="incorrect-button" onClick={() => handleTestResult(false)} disabled={!isFlipped || isUploadingResult}>
                        <XCircle width={18} strokeWidth={1.75} />
                        Incorrect
                    </button>

                    <button className="correct-button" onClick={() => handleTestResult(true)} disabled={!isFlipped || isUploadingResult}>
                        <CheckCircle2 width={18} strokeWidth={1.75} />
                        Correct
                    </button>
                </div>
                </>
                 ) : (
                    <FlashcardTestResults testFlashcards={testFlashcards}/>
                 )}
            </div>
        </div>
        </>
    )
}