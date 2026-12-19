export type Document = {
    id: string;
    name: string;
}

export type DocumentSelection = {
    document: Document;
    pageNumber: number;
}

export type UploadPDFProps = {
    onUploadSuccess: () => Promise<void>;
};