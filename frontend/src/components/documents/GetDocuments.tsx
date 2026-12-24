import type {Document, DocumentSelection} from '../../types';

// Retrieves and displays all PDFs from the backend
export default function GetDocuments({ documents, onDocumentSelect, selectedDocumentId }: {documents: Document[], onDocumentSelect: (document: DocumentSelection) => void, selectedDocumentId: string | undefined}) {

    return <>
    <div className="document-list-container">
        <span className="secondary-text">YOUR DOCUMENTS</span>

        <div className="document-list">
            {documents.map((document: any) => (
            <div className=
                {`document ${
                    document.id === selectedDocumentId ? "selected-document" : ""
                }`} key={document.id}
                
                onClick={() => onDocumentSelect({ document: document, pageNumber: 1 })}>
                <div className="document-icon"></div>
                <button className="secondary-text">{document.name}</button>
            </div>
        ))}
        </div>
    </div>
    
    </>
}