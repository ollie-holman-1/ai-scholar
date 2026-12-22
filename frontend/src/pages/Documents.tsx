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

// Entry point of application
function Documents() {
  // Stores the list of PDFs fetched from the backend
  const [pdfs, setPdfs] = useState<Document[]>([]);

  // Stores the currently selected PDF and its page number
  const [pdfSelection, setPdfSelection] = useState<DocumentSelection | null>(null);

  const flashcardModalRef = useRef<HTMLDialogElement>(null);

  // Function which is passed into the UploadPDF component
  // Refreshes list of PDFs for live updates, removes need for polling/refreshes
  async function refreshPDFs() {
    const response = await fetch('http://localhost:8000/documents');
    const data = await response.json();

    setPdfs(data);
  }

  // Refreshes PDFs on initial load of application
  useEffect(() => {
    refreshPDFs();
  }, []);

  return (
    <>
      <GenerateFlashcardModal ref={flashcardModalRef} selectedPdf={pdfSelection}/>

      <div className="page-container">
        <div className="panel-container">
          <div className="left-panel">
            <UploadDocument onUploadSuccess={refreshPDFs} />
            <GetDocuments pdfs={pdfs} onPdfSelect={setPdfSelection}/>
          </div>
        <div className="middle-panel">
          <DisplayPDF selectedPdf={pdfSelection} onNumberChange={setPdfSelection} />
        </div>
        <div className="right-panel">
          <SummaryDocument selectedPdf={pdfSelection} />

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
