import apiRequest from "./client";
import { BASE_URL } from "./client";
import type { UploadedDocumentResponse, GeneratedSummary, Document, Summary } from '../types';

export function getDocuments() {
    const endpoint = "/documents";

    return apiRequest<Document[]>(endpoint);
}

export function getPageSummary(document_id: string, page_number: number) {
    const endpoint = `/documents/${document_id}/summary/${page_number}`;
    return apiRequest<Summary>(endpoint);
}

export function generatePageSummary(document_id: string, page_number: number) {
    const endpoint = `/documents/${document_id}/summary/${page_number}`;
    const options = { method: 'POST' }
    return apiRequest<GeneratedSummary>(endpoint, options);
}

export function uploadDocument(formData: FormData) {
    const endpoint = "/upload_document";
    const options = {
        method: "POST",
        body: formData
    }

    return apiRequest<UploadedDocumentResponse>(endpoint, options);
}

export function getDocumentUrl(document_id: string) {
    return `${BASE_URL}/documents/${document_id}`;
}