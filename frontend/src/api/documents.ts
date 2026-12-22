import apiRequest from "./client";
import type { Document } from '../types';

export function getDocuments() {
    const endpoint = "/documents";

    return apiRequest<Document[]>(endpoint);
}