// React PDF Imports
import 'react-pdf/dist/Page/AnnotationLayer.css';
import 'react-pdf/dist/Page/TextLayer.css';
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url';

import { Document, Page, pdfjs } from 'react-pdf';

import { getDocumentUrl } from '../../api/documents';

pdfjs.GlobalWorkerOptions.workerSrc = workerUrl;

// Custom Types
import type { DocumentSelection } from '../../types';

import { ErrorBoundary } from 'react-error-boundary';
import { useEffect, useState, useRef } from 'react';

// TODO: Ensure minimum document width can be set, responsive design

// Component to display the selected PDF document and allow page navigation
export default function DisplayPDF({selectedPdf, onNumberChange}: {selectedPdf: DocumentSelection | null, onNumberChange: (pdf: DocumentSelection) => void}) {

    // Stores a reference to the container for width retreival
    const containerRef = useRef<HTMLDivElement>(null);

    const [numPages, setNumPages] = useState<number | null>(null);
    const [documentContainerWidth, setDocumentContainerWidth] = useState<number | undefined>(undefined)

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

    // Gets the document container width
    function storeDocumentContainerWidth() {
        if (containerRef.current) {
            console.log('Width: ' + containerRef.current.clientWidth)
            setDocumentContainerWidth(containerRef.current.clientWidth)
        }
    }

    // Updates document container width once on load and on resize
    // Used to resize the document and ensure fit within screen
    useEffect(() => {
        if (!containerRef.current) { return }
        storeDocumentContainerWidth()

        const observer = new ResizeObserver(() => {
            storeDocumentContainerWidth();
        })

        if (containerRef.current) {
            observer.observe(containerRef.current)
        }

        return () => observer.disconnect();
        
    }, [selectedPdf])

    return (
        <>
        {selectedPdf && (
            <div className="pdf-container">
                <div className="pdf-display" ref={containerRef}>
                    <ErrorBoundary fallback={<p>Error loading PDF.</p>}>
                        <Document file={getDocumentUrl(selectedPdf.document.id)} onLoadSuccess={({ numPages }) => onDocumentLoad(numPages)}>
                            <Page pageNumber={selectedPdf.pageNumber} width={documentContainerWidth} />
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