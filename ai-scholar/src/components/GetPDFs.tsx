import type {PDFDocument, PDFSelection} from '../types';

// Retrieves and displays all PDFs from the backend
function getPDFs({ pdfs, onPdfSelect }: {pdfs: PDFDocument[], onPdfSelect: (pdf: PDFSelection) => void}) {

    return <>
    <h3>Your documents</h3>

    {pdfs.map((pdf: any) => (
        <div className="pdf-item" key={pdf.id}>
            <button onClick={() => onPdfSelect({ document: pdf, pageNumber: 1 })}>{pdf.name}</button>
        </div>
    ))}
    </>
}

export default getPDFs;