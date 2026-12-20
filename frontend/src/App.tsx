import './App.css'

import { Routes, Route} from "react-router";
import Documents from './pages/Documents.tsx';
import { Navigation } from './components/Navigation.tsx';

// Entry point of application
function App() {

  return (
      <div className="app-layout">

        <Navigation />

        <div className="page-container">
          <Routes>
            <Route path="/" element={<Documents />} />
            <Route path="/flashcards" element={<div>hi</div>} />
          </Routes>
        </div>

      </div>
  )
}

export default App
