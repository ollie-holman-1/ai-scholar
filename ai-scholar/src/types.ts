export type PDFDocument = {
    id: string;
    name: string;
}

export type UploadPDFProps = {
    onUploadSuccess: () => Promise<void>;
};