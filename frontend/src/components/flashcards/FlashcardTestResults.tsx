import { NavLink } from 'react-router';
import { ArrowLeft, CheckCircle2, XCircle, Trophy, Clock, Timer } from 'lucide-react';

import '../../styles/components/flashcards/FlashcardTestResults.css';

import type { TestFlashcard } from '../../types';

// Important markdown and latex libraries
import Markdown from 'react-markdown';
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css';

export default function FlashcardTestResults({testFlashcards} : {testFlashcards: TestFlashcard[]}) {

    const totalQuestions = testFlashcards.length;
    const correctAnswers = testFlashcards.filter(
        flashcard => flashcard.result === 1
    ).length;
    const incorrectAnswers = totalQuestions - correctAnswers;

    // Guard against 0 division
    const accuracy = totalQuestions > 0
        ? Math.round((correctAnswers / totalQuestions) * 100)
        : 0;

    // Sums up all response_time_ms values
    const totalResponseTime = testFlashcards.reduce(
        (total, flashcard) => total + (flashcard.response_time_ms ?? 0),
        0
    )

    // Calculates the average response time
    const averageResponseTime = totalQuestions > 0 
        ? totalResponseTime / totalQuestions 
        : 0;

    return (
        <>
            <div className="header">
                <div className="titles">
                    <h2 className="title">Test results</h2>
                    <span className="subtitle">You've completed your flashcard test. Here's how you performed.</span>
                </div>
            </div>

            <div className="flashcard result-summary">
                <div className="result-summary-top">
                    <div className="result-summary-icon">
                        <Trophy width={22} strokeWidth={2} />
                    </div>

                    <span>Session complete!</span>
                </div>

                <div className="result-summary-middle">
                    <div
                        className="accuracy-wheel"
                        style={{
                            background: `conic-gradient(
                                #493EAE ${accuracy}%,
                                #EEEBFA 0
                            )`
                        }}
                    >
                        <div className="accuracy-wheel-inner">
                            <span className="accuracy-value">{accuracy}%</span>
                            <span className="accuracy-label">Accuracy</span>
                        </div>
                    </div>

                    
                </div>

                <span className="accuracy-text">You answered {correctAnswers} out of {totalQuestions} questions correctly</span>
            </div>

            <div className="test-statistics">
                <div className="statistic-card correct">
                    <div className="statistic-icon">
                        <CheckCircle2 width={18} strokeWidth={1.75} />
                    </div>

                    <h2>{correctAnswers}</h2>

                    <span>Correct answers</span>
                </div>

                <div className="statistic-card incorrect">
                    <div className="statistic-icon">
                        <XCircle width={18} strokeWidth={1.75} />
                    </div>

                    <h2>{incorrectAnswers}</h2>

                    <span>Incorrect answers</span>
                </div>

                <div className="statistic-card">
                    <div className="statistic-icon">
                        <Clock width={18} strokeWidth={1.75} />
                    </div>

                    <h2>{(averageResponseTime / 1000).toFixed(1)}s</h2>

                    <span>Average recall time</span>
                </div>

                <div className="statistic-card">
                    <div className="statistic-icon">
                        <Timer width={18} strokeWidth={1.75} />
                    </div>

                    <h2>{(totalResponseTime / 1000).toFixed(1)}s</h2>

                    <span>Total recall time</span>
                </div>
            </div>

            <div className="question-breakdown">
                <div className="question-breakdown-header">
                    <h3>Question breakdown</h3>
                    <span>Review your performance on each flashcard.</span>
                </div>

                <div className="question-breakdown-list">

                    {testFlashcards.map((flashcard) => (
                        <div className="question-breakdown-item" key={flashcard.id}>
                            <div className={`
                                question-result-icon 
                                ${flashcard.result == 1 ? 'correct' : 'incorrect'}
                            `}>
                                {
                                    flashcard.result == 1 
                                    ? <CheckCircle2 width={18} strokeWidth={1.75} /> 
                                    : <XCircle width={18} strokeWidth={1.75} />
                                }  
                            </div>

                            <div className="question-breakdown-content">
                                <span>Question {flashcard.position + 1}</span>
                                <Markdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
                                    { flashcard.question }
                                </Markdown>
                            </div>

                            <div className="question-recall-time">
                                <Clock width={14} strokeWidth={1.75} />
                                <span>
                                    {
                                    flashcard.response_time_ms !== null
                                    ? `${(flashcard.response_time_ms / 1000).toFixed(1)}s`
                                    : "—"
                                    }
                                </span>
                            </div>
                        </div>
                    ))}
                </div>
            </div>

            <div className="test-result-actions">
                <NavLink to="/flashcards" className="back-link">
                    <ArrowLeft width={18} strokeWidth={1.75} />
                    Back to flashcards
                </NavLink>
            </div>
        </>
    )
}