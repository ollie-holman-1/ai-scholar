// TODO:
// Better and consistent design and styling pattern
// Proper input logo and placeholder design

import '../App.css'

import { useEffect, useState, useRef } from 'react';

import DeckCard from '../components/flashcards/DeckCard.tsx';
import CreateDeckModal from '../components/flashcards/CreateDeckModal.tsx';
import RenameDeckModal from '../components/flashcards/RenameDeckModal.tsx';

import type { FlashcardDeck } from '../types';

import { getFlashcardDecks, deleteFlashcardDeck } from '../api/flashcards';

import { Search, Plus } from 'lucide-react';

function Flashcards() {

  // Holds deck data states
  const [flashcardDecks, setFlashcardDecks] = useState<FlashcardDeck[]>()
  const [selectedDeck, setSelectedDeck] = useState<FlashcardDeck>()

  // Search state
  const [deckSearchField, setDeckSearchField] = useState<string>('');

  // Deck Modals
  const createDeckModal = useRef<HTMLDialogElement>(null);
  const renameDeckModal = useRef<HTMLDialogElement>(null);

  async function refreshFlashcardDecks() {
    const data = await getFlashcardDecks();
    setFlashcardDecks(data);
  }

  async function deleteDeck(id: number) {
    try {
      const has_deleted = await deleteFlashcardDeck(id);

      if (has_deleted == 1) {
        refreshFlashcardDecks();
      }
    } catch (error) {
      console.error(`Unable to delete deck with error ${error}`);
      return;
    }
  }

  useEffect(() => {
      refreshFlashcardDecks();
  }, []);

  function handleDeckSearch(searchText: string) {
    setDeckSearchField(searchText)

    // const filteredFlashcardDecks = flashcardDecks?.filter((deck) => { 
    //   deck.name.toLowerCase().includes(searchText.toLowerCase())
    // })
  }

  return (
    <>
    <RenameDeckModal renameDeckModal={renameDeckModal} refreshFlashcardDecks={refreshFlashcardDecks} selectedDeck={selectedDeck}/>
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
          <input placeholder="Search your decks" onChange={(event) => handleDeckSearch(event.currentTarget.value)} />
          <p>{deckSearchField}</p>
        </div>

        <div className="flashcard-decks">
          <span className="secondary-text">YOUR DECKS</span>

          <div className="flashcard-deck-grid">
            {/* {flashcardDecks?.map((fDeck: any) => {
              return <DeckCard key={fDeck.id} deck={fDeck} deleteFlashcard={deleteFlashcard} renameDeckModal={renameDeckModal} setSelectedDeck={setSelectedDeck} />
            })} */}
            {flashcardDecks?.filter((deck) => {
              return deck.name.toLowerCase().includes(deckSearchField.toLowerCase())
            }).map((deck) => {
              return <DeckCard 
                      key={deck.id} 
                      deck={deck} 
                      deleteDeck={deleteDeck} 
                      renameDeckModal={renameDeckModal} 
                      setSelectedDeck={setSelectedDeck} 
                    />
            })}
          </div>
        </div>
        
      </div>
        
    </div>
    </>
  )
}

export default Flashcards
