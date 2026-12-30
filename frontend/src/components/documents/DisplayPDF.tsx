// React PDF Imports
import 'react-pdf/dist/Page/AnnotationLayer.css';
import 'react-pdf/dist/Page/TextLayer.css';
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url';

import { Document, Page, pdfjs } from 'react-pdf';

import { getDocumentUrl } from '../../api/documents';
import  SelectionToolbar  from './SelectionToolbar';

import { FileText } from 'lucide-react';

import '../../styles/components/documents/DisplayPDF.css';

pdfjs.GlobalWorkerOptions.workerSrc = workerUrl;

// Custom Types
import type { DocumentSelection } from '../../types';

import { ErrorBoundary } from 'react-error-boundary';
import { useEffect, useState, useRef } from 'react';

// TODO: Ensure minimum document width can be set, responsive design

// Stores the text selection for select to clarify functionality.
type TextSelection = {
    text: string;
    coordinates: DOMRect;
    // x: number;
    // y: number;
}

// Component to display the selected PDF document and allow page navigation
export default function DisplayPDF({selectedPdf, onNumberChange, onClarify}: {selectedPdf: DocumentSelection | null, onNumberChange: (pdf: DocumentSelection) => void, onClarify: (text: string) => void}) {

    // Stores a reference to the container for width retreival
    const containerRef = useRef<HTMLDivElement>(null);

    const [numPages, setNumPages] = useState<number | null>(null);
    const [documentContainerWidth, setDocumentContainerWidth] = useState<number | undefined>(undefined)

    // Holds text selection state
    const [textSelection, setTextSelection] = useState<TextSelection | null>(null);

    function checkSelection() {
        setTextSelection(null);

        const selection = window.getSelection();
        const selectedText = selection?.toString();

        if (selection && selectedText && selectedText != '') {
            const selectionCoordinates = selection.getRangeAt(0).getBoundingClientRect()

            console.log(selectionCoordinates);

            setTextSelection({
                text: selectedText,
                coordinates: selectionCoordinates
            })
        }

        
    }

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

        {textSelection && (
            <SelectionToolbar selectedDocument={selectedPdf} textSelection={textSelection} onClarify={onClarify} />
        )}

        {selectedPdf ? (
            <div className="pdf-container">
                <div className="pdf-display" ref={containerRef}>
                    <ErrorBoundary fallback={<p>Error loading PDF.</p>}>
                        <Document file={getDocumentUrl(selectedPdf.document.id)} onLoadSuccess={({ numPages }) => onDocumentLoad(numPages)}>
                            <Page onMouseUp={checkSelection} pageNumber={selectedPdf.pageNumber} width={documentContainerWidth} />
                        </Document>
                    </ErrorBoundary>
                </div>

                <div className="pdf-page-navigation">
                        <button className="prev-button" onClick={decrementPage}>Previous</button>
                         <p>Page {selectedPdf.pageNumber} of {numPages}</p>
                        <button className="next-button" onClick={incrementPage}>Next</button>
                </div>
                
            </div>
        ) : (
            <div className="empty-state display-pdf">
                <div className="empty-state-header">
                    <div className="empty-state-icon">
                        <FileText size={20} strokeWidth={1.75} />
                    </div>
                    <span>No document selected</span>
                </div>

                <span className="empty-state-text">
                    Select a document from your library or upload a new one to get started.
                </span>
            </div>
        )}
        </>
    );
}