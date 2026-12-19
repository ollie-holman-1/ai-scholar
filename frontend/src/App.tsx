import './App.css'

import { useState, useEffect } from 'react';

// Custom Types
import type { Document, DocumentSelection } from './types';

// Custom Components from /components
import UploadDocument from './components/UploadDocument';
import GetDocuments from './components/GetDocuments';
import DisplayPDF from './components/DisplayPDF';
import SummaryDocument from './components/SummaryDocument';

// Entry point of application
function App() {
  // Stores the list of PDFs fetched from the backend
  const [pdfs, setPdfs] = useState<Document[]>([]);

  // Stores the currently selected PDF and its page number
  const [pdfSelection, setPdfSelection] = useState<DocumentSelection | null>(null);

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
      <div className="page-container">
        <div className="header">
          <h1>Header</h1>
        </div>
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
        </div>
        </div>
        
        
      </div>
    </>
  )
}

export default App
