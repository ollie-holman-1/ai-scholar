// import './App.css'

import { Routes, Route} from "react-router";

import { Navigation } from './components/Navigation.tsx';

import Documents from './pages/Documents.tsx';
import Flashcards from './pages/Flashcards.tsx';
import StudyDeck from './pages/StudyDeck.tsx';
import FlashcardTest from './pages/FlashcardTest.tsx'


// Entry point of application
function App() {

  return (
      <div className="app-layout">

        <Navigation />

        <div className="page-container">
          <Routes>
            <Route path="/" element={ <Documents /> } />
            <Route path="/flashcards" element={ <Flashcards /> } />
            <Route path="/flashcards/:deckId" element={ <StudyDeck /> } />
            <Route path="/flashcard-test/:sessionId" element={ <FlashcardTest /> } />
          </Routes>
        </div>

      </div>
  )
}

export default App
