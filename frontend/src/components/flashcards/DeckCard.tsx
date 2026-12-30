import type { FlashcardDeck } from '../../types';

import '../../styles/components/flashcards/DeckCard.css';

import { NavLink } from 'react-router';

import type { Dispatch } from 'react';

import { useState, useEffect, useRef, type RefObject, type SetStateAction} from 'react';

import { Layers, Ellipsis, PlayCircle, ArrowRight, Edit2, Trash } from 'lucide-react';

export default function DeckCard({ deck, deleteDeck, renameDeckModal, setSelectedDeck }: { deck: FlashcardDeck, deleteDeck: (id: number) => Promise<void>, renameDeckModal: RefObject<HTMLDialogElement | null>, setSelectedDeck: Dispatch<SetStateAction<FlashcardDeck | undefined>> }) {

    // Ensures correct plural for flashcard amount    
    const flashcard_count_text = deck.flashcard_count == 1 ? 'flashcard' : 'flashcards'

    const [isMenuOpen, setIsMenuOpen] = useState<boolean>(false);

    const menuRef = useRef<HTMLDivElement>(null);

    function selectDeck() {
        setIsMenuOpen(false);
        setSelectedDeck(deck);
        renameDeckModal?.current?.showModal();
    }

    useEffect(() => {
        if (!isMenuOpen) return;

        function handleClickOutside(event: MouseEvent) {
            if (
                menuRef.current &&
                !menuRef.current.contains(event.target as Node)
            ) {
                setIsMenuOpen(false);
            }
        }

        document.addEventListener("mousedown", handleClickOutside);

        return () => {
            document.removeEventListener("mousedown", handleClickOutside);
        };
    }, [isMenuOpen]);

    return (
    <div className="deck">
            <div className="deck-top">
                <div className="deck-icon icon">
                    <Layers width={22} strokeWidth={2}/>
                </div>

                
                <div className="deck-options icon" ref={menuRef}>
                    <Ellipsis width={22} strokeWidth={2} onClick={() => setIsMenuOpen(previous => !previous)}/>

                    { isMenuOpen && (
                        <div className="deck-options-menu">
                            <button className="deck-option" onClick={selectDeck}> 
                                <Edit2 width={16} strokeWidth={1.75}/>
                                Rename
                            </button>
                            <button className="deck-option delete" onClick={() => deleteDeck(deck.id)}>
                                <Trash width={16} strokeWidth={1.75} />
                                Delete
                            </button>
                        </div>
                    )}
                    
                </div>

                
            </div>

            

            <div className="deck-middle">
                <p className="deck-title">{deck.name}</p>
                <p className="deck-subtitle">{deck.flashcard_count} {flashcard_count_text}</p>
            </div>

            <div className="deck-bottom">
                 <NavLink className="deck-actions" to={`/flashcards/${deck.id}`}>
                <div className="play-icon icon">
                    <PlayCircle width={18} strokeWidth={1.75} />
                </div>
                
               
                    <span>Study Deck</span>
                

                <div className="open-icon icon">
                    <ArrowRight width={18} strokeWidth={1.75} />
                </div>
                
            </NavLink>
            </div>
        </div>
    )
}