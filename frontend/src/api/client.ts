export const BASE_URL = "http://localhost:8000"

export default async function apiRequest<T>(
    endpoint: string,
    options: RequestInit = {}
): Promise<T> {
    const requestUrl = BASE_URL + endpoint;

    const response = await fetch(requestUrl, options)

    if (!response.ok) {
        throw new Error(`Error whilst executing request. Status: ${response.status}`);
    }

    return await response.json()
}

export async function apiStreamRequest(
    endpoint: string,
    options: RequestInit = {}
): Promise<Response> {
    const requestUrl = BASE_URL + endpoint;

    const response = await fetch(requestUrl, options)

    if (!response.ok) {
        throw new Error(`Error whilst executing request. Status: ${response.status}`);
    }

    return await response
}