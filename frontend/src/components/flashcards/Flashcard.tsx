import { RotateCcw } from 'lucide-react';

// Important markdown and latex libraries
import Markdown from 'react-markdown';
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css';

import type { Flashcard } from '../../types';

export default function Flashcard(
    {
        flashcard, 
        isFlipped, 
        onFlip,
        children
    }
        : 
    {
        flashcard: Flashcard | undefined, 
        isFlipped: boolean, 
        onFlip: () => void,
        children?: React.ReactNode
    }) 
    {

    const flashcardText = flashcard && (isFlipped ? flashcard.answer : flashcard.question);

    return (
        <div className="flashcard" onClick={onFlip}>
            <div className="flashcard-top">
                <span>{isFlipped ? "ANSWER" : "QUESTION"}</span>

                {children}
                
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
    )
}