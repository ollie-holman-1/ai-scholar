import '../App.css'

import DeckCard from '../components/flashcards/DeckCard.tsx';
import CreateDeckModal from '../components/flashcards/CreateDeckModal.tsx';

import { useEffect, useState, useRef } from 'react';

import type { FlashcardDeck } from '../types';

// Todo:
// Better and consistent design and styling pattern
// Proper input logo and placeholder design

function Flashcards() {

  const [flashcardDecks, setFlashcardDecks] = useState<FlashcardDeck[]>()

  const dialogRef = useRef<HTMLDialogElement>(null);

  async function getFlashcardDecks() {
    const response = await fetch('http://localhost:8000/all-flashcard-decks');
    const data = await response.json()
    setFlashcardDecks(data)
  }

  useEffect(() => {
    getFlashcardDecks()
  }, [])

  return (
    <>
    <CreateDeckModal dialogRef={dialogRef} getFlashcardDecks={getFlashcardDecks}/>

    <div className="page-container">
      <div className="content">
        <div className="header">
          <div className="titles">
            <h2 className="title">Flashcards</h2>
            <span className="subtitle">Manage your revision decks</span>
          </div>

          <div className="actions">
            <button className="action-button" onClick={() => dialogRef.current?.showModal()}>+ New Deck</button>
          </div>
        </div>

        <div className="search">
          <input placeholder="Search your decks" />
        </div>

        <div className="flashcard-decks">
          <span>YOUR DECKS</span>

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
