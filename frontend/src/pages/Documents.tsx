import '../App.css'

import { useState, useEffect, useRef } from 'react';

// Custom Types
import type { Document, DocumentSelection } from '../types';

// Custom Components from /components
import UploadDocument from '../components/documents/UploadDocument';
import GetDocuments from '../components/documents/GetDocuments';
import DisplayPDF from '../components/documents/DisplayPDF';
import SummaryDocument from '../components/documents/SummaryDocument';
import GenerateFlashcardModal from '../components/flashcards/GenerateFlashcardModal';

// API
import { getDocuments } from '../api/documents';

// Entry point of application
function Documents() {
  // Stores the list of PDFs fetched from the backend
  const [documents, setDocuments] = useState<Document[]>([]);

  // Stores the currently selected PDF and its page number
  const [documentSelection, setDocumentSelection] = useState<DocumentSelection | null>(null);

  const flashcardModalRef = useRef<HTMLDialogElement>(null);

  // Function which is passed into the UploadPDF component
  // Refreshes list of PDFs for live updates, removes need for polling/refreshes
  async function refreshDocuments() {
    const documents = await getDocuments();

    setDocuments(documents);
  }

  // Refreshes PDFs on initial load of application
  useEffect(() => {
    refreshDocuments();
  }, []);

  return (
    <>
      <GenerateFlashcardModal ref={flashcardModalRef} selectedPdf={documentSelection}/>

      <div className="page-container">
        <div className="panel-container">
          <div className="left-panel">
            <h3>Documents</h3>
            <UploadDocument onUploadSuccess={refreshDocuments} />
            <GetDocuments documents={documents} onDocumentSelect={setDocumentSelection} selectedDocumentId={documentSelection?.document.id}/>
          </div>
        <div className="middle-panel">
          <DisplayPDF selectedPdf={documentSelection} onNumberChange={setDocumentSelection} />
        </div>
        <div className="right-panel">
          <SummaryDocument selectedDocument={documentSelection} />

        {/* TODO: Create a component */}
          <div className="flashcard-actions">
            <button className="action-button" onClick={() => flashcardModalRef.current?.showModal()}>Generate Flashcards</button>
          </div>
        </div>
        </div>
        
        
      </div>
    </>
  )
}

export default Documents
