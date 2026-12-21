import type { FlashcardDeck } from '../../types';

import { NavLink } from 'react-router';

export default function DeckCard({ deck }: { deck: FlashcardDeck }) {

    // Ensures correct plural for flashcard amount    
    const flashcard_count_text = deck.flashcard_count == 1 ? 'flashcard' : 'flashcards'

    return (
    <div className="deck">
            <div className="deck-top">
            <div className="deck-icon">

            </div>

            <div className="deck-options">

            </div>
            </div>

            <div className="deck-middle">
            <p className="deck-title">{deck.name}</p>
            <p className="deck-subtitle">{deck.flashcard_count} {flashcard_count_text}</p>
            </div>

            <div className="deck-bottom">
            <div className="deck-actions">
                <NavLink to={`/flashcards/${deck.id}`}>
                    <span>Study Deck</span>
                </NavLink>
                
            </div>
            </div>
        </div>
    )
}