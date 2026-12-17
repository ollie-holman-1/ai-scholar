// React PDF Imports
import 'react-pdf/dist/Page/AnnotationLayer.css';
import 'react-pdf/dist/Page/TextLayer.css';
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url';

import { Document, Page, pdfjs } from 'react-pdf';

pdfjs.GlobalWorkerOptions.workerSrc = workerUrl;

// Custom Types
import type { PDFSelection } from '../types';

import { ErrorBoundary } from 'react-error-boundary';
import { useState } from 'react';

// Component to display the selected PDF document and allow page navigation
export default function DisplayPDF({selectedPdf, onNumberChange}: {selectedPdf: PDFSelection | null, onNumberChange: (pdf: PDFSelection) => void}) {

    const [numPages, setNumPages] = useState<number | null>(null);

    // Page navigation function on increment/decrement
    function incrementPage() {
        if (selectedPdf && selectedPdf.pageNumber < (numPages ?? 1)) { 
            onNumberChange({ document: selectedPdf.document, pageNumber: selectedPdf.pageNumber + 1 });
        }
    }

    function decrementPage() {
        if (selectedPdf && selectedPdf.pageNumber > 1) { 
            onNumberChange({ document: selectedPdf.document, pageNumber: selectedPdf.pageNumber - 1 });
        }
    }

    // Sets default variables when new document is loaded, sets page number to 1
    function onDocumentLoad(numPages: number) {
        if (selectedPdf) {
            setNumPages(numPages);
            onNumberChange({ document: selectedPdf.document, pageNumber: 1 });
        }
    }

    return (
        <>
        {selectedPdf && (
            <div className="pdf-container">
                <div className="pdf-display">
                    <ErrorBoundary fallback={<p>Error loading PDF.</p>}>
                        <Document file={`http://localhost:8000/documents/${selectedPdf.document.id}`} onLoadSuccess={({ numPages }) => onDocumentLoad(numPages)}>
                            <Page pageNumber={selectedPdf.pageNumber} />
                        </Document>
                    </ErrorBoundary>
                </div>

                <div className="page-navigation">
                        <button className="prev-button" onClick={decrementPage}>Previous</button>
                         <p>Page {selectedPdf.pageNumber} of {numPages}</p>
                        <button className="next-button" onClick={incrementPage}>Next</button>
                </div>
                
            </div>
        )}
        </>
    );
}