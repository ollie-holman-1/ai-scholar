// ;

import '../styles/pages/Documents.css';

import { useState, useEffect, useRef } from 'react';

// Custom Types
import type { Document, DocumentSelection } from '../types';

// Custom Components from /components
import UploadDocument from '../components/documents/UploadDocument';
import GetDocuments from '../components/documents/GetDocuments';
import DisplayPDF from '../components/documents/DisplayPDF';
import SummaryDocument from '../components/documents/SummaryDocument';
import GenerateFlashcardModal from '../components/flashcards/GenerateFlashcardModal';
import ClarificationPanel from '../components/documents/ClarificationPanel';

// API
import { getDocuments } from '../api/documents';
import { generateClarification } from '../api/clarification';

// Icons
import { Sparkles } from 'lucide-react';

// Entry point of application
function Documents() {
  // Stores the list of PDFs fetched from the backend
  const [documents, setDocuments] = useState<Document[]>([]);

  // Stores the currently selected PDF and its page number
  const [documentSelection, setDocumentSelection] = useState<DocumentSelection | null>(null);

  const [activeTab, setActiveTab] = useState<"summary" | "clarify">("summary");

  const flashcardModalRef = useRef<HTMLDialogElement>(null);

  const [clarification, setClarification] = useState<string>('')

  // Function which is passed into the UploadPDF component
  // Refreshes list of PDFs for live updates, removes need for polling/refreshes
  async function refreshDocuments() {
    const documents = await getDocuments();

    setDocuments(documents);
  }

  // Function which is passed into toolbar, runs on clarification request
  async function onClarify(text: string) {
    setActiveTab('clarify')

    if (documentSelection) {
        try {
            const clarification = await generateClarification(documentSelection?.document.id, documentSelection?.pageNumber, text)
            
            // As streamed response, we need a reader
            const reader = clarification.body?.getReader();

            // Decoder needed as response in form of bits
            const decoder = new TextDecoder();

            // Reader function is recursive and allows to view the next chunk
            await reader?.read().then(function processClarification({done, value}): Promise<void> | void {
                if (done) {
                    setClarification(previous => previous + decoder.decode());
                    console.log("Clarification stream complete");
                    return;
                }

                // Decode the next chunk
                const chunk = decoder.decode(value, { stream: true });

                // Proceduraly append to the clarification text
                setClarification(previous => previous + chunk);

                // Recursively call the reader function
                return reader.read().then(processClarification);
            })
            
        } catch {
            console.log("little error");
        }
    }
    // console.log("We want a clarification with text: " + text)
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
            
          <div className="panel left">
            <h3 className="panel-title">Documents</h3>

            <div className="panel-controls">
                <UploadDocument onUploadSuccess={refreshDocuments} />
            </div>
            
            <div className="panel-content">
                <span className="panel-subtitle">Your documents</span>

                <GetDocuments 
                    documents={documents} 
                    onDocumentSelect={setDocumentSelection} 
                    selectedDocumentId={documentSelection?.document.id}
                />
            </div> 
          </div>

        <div className="panel middle">
            <DisplayPDF 
                selectedPdf={documentSelection} 
                onNumberChange={setDocumentSelection} 
                onClarify={onClarify}
            />
        </div>

        <div className="panel right">
            <h3 className="panel-title">Study assistant</h3>

            <div className="panel-controls">
                <div className="assistant-tabs">
                    <button 
                        className={`tab ${activeTab == 'summary' ? 'active' : ''}`}
                        onClick={() => setActiveTab('summary')}
                    >
                        Summary
                    </button>

                    <button 
                        className={`icon tab ${activeTab == 'clarify' ? 'active' : ''}`}
                        onClick={() => setActiveTab('clarify')}
                    >
                        <Sparkles width={16} strokeWidth={1.75}/>
                        Clarify
                    </button>
                </div>
            </div>
            

            <div className="panel-content">
                <span className="panel-subtitle">
                    {activeTab == 'summary' ? 'Page summary' : ' Clarification'}
                </span>
                
                <div hidden={activeTab !== "summary"}>
                    <SummaryDocument selectedDocument={documentSelection} />
                </div>

                <div hidden={activeTab !== "clarify"}>
                    <ClarificationPanel clarification={clarification} />
                </div>

                {documentSelection && (
                    <div className="flashcard-actions-home">
                        <button className="action-button" onClick={() => flashcardModalRef.current?.showModal()}>Generate Flashcards</button>
                    </div>
                )}
                
            </div>
          
        </div>
        </div>
        
        
      </div>
    </>
  )
}

export default Documents
