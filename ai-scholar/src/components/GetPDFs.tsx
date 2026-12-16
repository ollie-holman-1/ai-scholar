import type {PDFDocument} from '../types';

function getPDFs({ pdfs, onPdfSelect }: {pdfs: PDFDocument[], onPdfSelect: (pdf: PDFDocument) => void}) {

    return <>
    <h1>Uploaded PDFs</h1>

    {pdfs.map((pdf: any) => (
        <div className="pdf-item" key={pdf.id}>
            <button onClick={() => onPdfSelect(pdf)}>{pdf.name}</button>
        </div>
    ))}
    </>
}

export default getPDFs;