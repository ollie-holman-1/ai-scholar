import './App.css'
import type { PDFDocument } from './types';
import { useState, useEffect } from 'react';

import UploadPDF from './components/UploadPDF';
import GetPDFs from './components/GetPDFs';
import DisplayPDF from './components/DisplayPDF';

function App() {
  const [pdfs, setPdfs] = useState<PDFDocument[]>([]);
  const [selectedPdf, setSelectedPdf] = useState<PDFDocument | null>(null);

  async function refreshPDFs() {
    const response = await fetch('http://localhost:8000/documents');
    const data = await response.json();

    setPdfs(data);
  }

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
            <GetPDFs pdfs={pdfs} onPdfSelect={setSelectedPdf}/>
          </div>
        <div className="middle-panel">
          <DisplayPDF selectedPdf={selectedPdf} />
        </div>
        <div className="right-panel">
          
        </div>
        </div>
        
        
      </div>
    </>
  )
}

export default App
