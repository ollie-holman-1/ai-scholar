import type {PDFDocument} from '../types';

function getPDFs({ pdfs, onPdfSelect }: {pdfs: PDFDocument[], onPdfSelect: (pdf: PDFDocument) => void}) {

    return <>
    <h3>Your documents</h3>

    {pdfs.map((pdf: any) => (
        <div className="pdf-item" key={pdf.id}>
            <button onClick={() => onPdfSelect(pdf)}>{pdf.name}</button>
        </div>
    ))}
    </>
}

export default getPDFs;