import 'react-pdf/dist/Page/AnnotationLayer.css';
import 'react-pdf/dist/Page/TextLayer.css';
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url';

import type { PDFDocument } from '../types';

import { Document, Page, pdfjs } from 'react-pdf';

import { ErrorBoundary } from 'react-error-boundary';

import { useState } from 'react';

pdfjs.GlobalWorkerOptions.workerSrc = workerUrl;

export default function DisplayPDF({selectedPdf}: {selectedPdf: PDFDocument | null}) {

    const [numPages, setNumPages] = useState<number | null>(null);
    const [pageNumber, setPageNumber] = useState<number>(1);

    function incrementPage() {
        if (pageNumber < (numPages ?? 1)) { setPageNumber(prev => prev + 1);}
    }

    function decrementPage() {
        console.log('decrementPage called');
        if (pageNumber > 1) { setPageNumber(prev => prev - 1);}
        console.log(pageNumber, numPages);
    }

    function onDocumentLoad(numPages: number) {
        setNumPages(numPages);
        setPageNumber(1); // Reset to the first page when a new document is loaded
    }

    return (
        <>
        {selectedPdf && (
            <div className="pdf-container">
                <div className="pdf-display">
                    <ErrorBoundary fallback={<p>Error loading PDF.</p>}>
                        <Document file={`http://localhost:8000/documents/${selectedPdf.id}`} onLoadSuccess={({ numPages }) => onDocumentLoad(numPages)}>
                            <Page pageNumber={pageNumber} />
                        </Document>
                    </ErrorBoundary>
                </div>

                <div className="page-navigation">
                        <button className="prev-button" onClick={decrementPage}>Previous</button>
                         <p>Page {pageNumber} of {numPages}</p>
                        <button className="next-button" onClick={incrementPage}>Next</button>
                </div>
                
            </div>
        )}
        </>
    );
}