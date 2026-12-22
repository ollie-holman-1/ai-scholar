import type {Document, DocumentSelection} from '../../types';

// Retrieves and displays all PDFs from the backend
export default function GetDocuments({ documents, onDocumentSelect }: {documents: Document[], onDocumentSelect: (document: DocumentSelection) => void}) {

    return <>
    <h3>Your documents</h3>

    {documents.map((document: any) => (
        <div className="pdf-item" key={document.id}>
            <button onClick={() => onDocumentSelect({ document: document, pageNumber: 1 })}>{document.name}</button>
        </div>
    ))}
    </>
}