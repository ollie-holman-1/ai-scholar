// TODO:
// Better and consistent design and styling pattern
// Proper input logo and placeholder design

import '../App.css'

import { useEffect, useState, useRef } from 'react';

import DeckCard from '../components/flashcards/DeckCard.tsx';
import CreateDeckModal from '../components/flashcards/CreateDeckModal.tsx';

import type { FlashcardDeck } from '../types';
import { getFlashcardDecks } from '../api/flashcards';

import { Search, Plus } from 'lucide-react';

function Flashcards() {

  const [flashcardDecks, setFlashcardDecks] = useState<FlashcardDeck[]>()
  const createDeckModal = useRef<HTMLDialogElement>(null);

  async function refreshFlashcardDecks() {
    const data = await getFlashcardDecks();
    setFlashcardDecks(data);
  }

  useEffect(() => {
      refreshFlashcardDecks();
  }, []);

  return (
    <>
    <CreateDeckModal createDeckModal={createDeckModal} refreshFlashcardDecks={refreshFlashcardDecks}/>

    <div className="page-container">
      <div className="content">
        <div className="header">
          <div className="titles">
            <h2 className="title">Flashcards</h2>
            <span className="subtitle">Manage your revision decks</span>
          </div>

          <div className="actions">
            <button className="action-button" onClick={() => createDeckModal.current?.showModal()}>
              <Plus width={18} strokeWidth={1.75} />
              New Deck
            </button>
          </div>
        </div>

        <div className="search">
          <Search width={18} strokeWidth={1.75} />
          <input placeholder="Search your decks" />
        </div>

        <div className="flashcard-decks">
          <span className="secondary-text">YOUR DECKS</span>

          <div className="flashcard-deck-grid">
            {flashcardDecks?.map((fDeck: any) => {
              return <DeckCard key={fDeck.id} deck={fDeck} />
            })}
          </div>
        </div>
        
      </div>
        
    </div>
    </>
  )
}

export default Flashcards
