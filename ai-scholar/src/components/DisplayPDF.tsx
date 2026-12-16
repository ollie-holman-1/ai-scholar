import 'react-pdf/dist/Page/AnnotationLayer.css';
import 'react-pdf/dist/Page/TextLayer.css';
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url';

import type { PDFDocument } from '../types';

import { Document, Page, pdfjs } from 'react-pdf';

import { useState } from 'react';

pdfjs.GlobalWorkerOptions.workerSrc = workerUrl;

export default function DisplayPDF({selectedPdf}: {selectedPdf: PDFDocument | null}) {

    const [numPages, setNumPages] = useState<number | null>(null);
    const [pageNumber, setPageNumber] = useState<number>(1);

    function incrementPage() {
        if (pageNumber < (numPages ?? 1)) { setPageNumber(prev => prev + 1);}
    }

    function decrementPage() {
        if (pageNumber > (numPages ?? 1)) { setPageNumber(prev => prev - 1);}
    }

    return (
        <>
        {selectedPdf && (
            <div className="pdf-display">
                <Document file={`http://localhost:8000/documents/${selectedPdf.id}`} onLoadSuccess={({ numPages }) => setNumPages(numPages)}>
                    <Page pageNumber={pageNumber} />
                </Document>


                <div className="navigation-buttons">
                    <button className="prev-button" onClick={decrementPage}>Previous</button>
                    <button className="next-button" onClick={incrementPage}>Next</button>
                </div>
            </div>
        )}
        </>
    );
}