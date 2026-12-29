// TODO:
// Fix markdown/latex styling and content glitches

// import '../App.css';

import { NavLink } from 'react-router';
import { ArrowLeft, RotateCcw, CheckCircle2, XCircle, Trophy, Clock, Timer } from 'lucide-react';

// Important markdown and latex libraries
import Markdown from 'react-markdown';
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css';

export default function FlashcardTestResults() {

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
                                #493EAE 50%,
                                #EEEBFA 0
                            )`
                        }}
                    >
                        <div className="accuracy-wheel-inner">
                            <span className="accuracy-value">50%</span>
                            <span className="accuracy-label">Accuracy</span>
                        </div>
                    </div>

                    
                </div>

                <span className="accuracy-text">You answered 8 out of 10 flashcard correctly</span>
            </div>

            <div className="test-statistics">
                <div className="statistic-card correct">
                    <div className="statistic-icon">
                        <CheckCircle2 width={18} strokeWidth={1.75} />
                    </div>

                    <h2>5</h2>

                    <span>Correct answers</span>
                </div>

                <div className="statistic-card incorrect">
                    <div className="statistic-icon">
                        <XCircle width={18} strokeWidth={1.75} />
                    </div>

                    <h2>5</h2>

                    <span>Incorrect answers</span>
                </div>

                <div className="statistic-card">
                    <div className="statistic-icon">
                        <Clock width={18} strokeWidth={1.75} />
                    </div>

                    <h2>30s</h2>

                    <span>Average recall time</span>
                </div>

                <div className="statistic-card">
                    <div className="statistic-icon">
                        <Timer width={18} strokeWidth={1.75} />
                    </div>

                    <h2>6.4s</h2>

                    <span>Total recall time</span>
                </div>
            </div>

            <div className="question-breakdown">
                <div className="question-breakdown-header">
                    <h3>Question breakdown</h3>
                    <span>Review your performance on each flashcard.</span>
                </div>

                <div className="question-breakdown-list">

                    <div className="question-breakdown-item">
                        <div className="question-result-icon correct">
                            <CheckCircle2 width={18} strokeWidth={1.75} />
                        </div>

                        <div className="question-breakdown-content">
                            <span>Question 1</span>
                            <p>What are the three properties of an equivalence relation?</p>
                        </div>

                        <div className="question-recall-time">
                            <Clock width={14} strokeWidth={1.75} />
                            <span>4.2s</span>
                        </div>
                    </div>

                    <div className="question-breakdown-item">
                        <div className="question-result-icon incorrect">
                            <XCircle width={18} strokeWidth={1.75} />
                        </div>

                        <div className="question-breakdown-content">
                            <span>Question 2</span>
                            <p>What is an injective function?</p>
                        </div>

                        <div className="question-recall-time">
                            <Clock width={14} strokeWidth={1.75} />
                            <span>12.4s</span>
                        </div>
                    </div>

                    <div className="question-breakdown-item">
                        <div className="question-result-icon correct">
                            <CheckCircle2 width={18} strokeWidth={1.75} />
                        </div>

                        <div className="question-breakdown-content">
                            <span>Question 3</span>
                            <p>When is a square matrix invertible?</p>
                        </div>

                        <div className="question-recall-time">
                            <Clock width={14} strokeWidth={1.75} />
                            <span>3.8s</span>
                        </div>
                    </div>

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