export type PDFDocument = {
    id: string;
    name: string;
}

export type PDFSelection = {
    document: PDFDocument;
    pageNumber: number;
}

export type UploadPDFProps = {
    onUploadSuccess: () => Promise<void>;
};