import './App.css'

import { useState, useEffect } from 'react';

// Custom Types
import type { PDFDocument, PDFSelection } from './types';

// Custom Components from /components
import UploadPDF from './components/UploadPDF';
import GetPDFs from './components/GetPDFs';
import DisplayPDF from './components/DisplayPDF';
import SummaryPDF from './components/SummaryPDF';

// Entry point of application
function App() {
  // Stores the list of PDFs fetched from the backend
  const [pdfs, setPdfs] = useState<PDFDocument[]>([]);

  // Stores the currently selected PDF and its page number
  const [pdfSelection, setPdfSelection] = useState<PDFSelection | null>(null);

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
            <UploadPDF onUploadSuccess={refreshPDFs} />
            <GetPDFs pdfs={pdfs} onPdfSelect={setPdfSelection}/>
          </div>
        <div className="middle-panel">
          <DisplayPDF selectedPdf={pdfSelection} onNumberChange={setPdfSelection} />
        </div>
        <div className="right-panel">
          <SummaryPDF selectedPdf={pdfSelection} />
        </div>
        </div>
        
        
      </div>
    </>
  )
}

export default App
