import { apiStreamRequest } from "./client";
// import type { Clarification } from "../types";

export function generateClarification(document_id: string, page_number: number, text: string) {
    const endpoint = `/documents/${document_id}/pages/${page_number}/clarify?text=${text}`
    const options = {
        method: 'POST'
    }

    return apiStreamRequest(endpoint, options);
}