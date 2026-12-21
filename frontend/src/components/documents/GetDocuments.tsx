import type {Document, DocumentSelection} from '../../types';

// Retrieves and displays all PDFs from the backend
export default function GetDocuments({ pdfs, onPdfSelect }: {pdfs: Document[], onPdfSelect: (pdf: DocumentSelection) => void}) {

    return <>
    <h3>Your documents</h3>

    {pdfs.map((pdf: any) => (
        <div className="pdf-item" key={pdf.id}>
            <button onClick={() => onPdfSelect({ document: pdf, pageNumber: 1 })}>{pdf.name}</button>
        </div>
    ))}
    </>
}