import type { DocumentSelection } from '../../types';

import { useEffect, useState } from 'react';

// Important markdown and latex libraries
import Markdown from 'react-markdown';
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css';

// Component to display the summary of the selected PDF page
export default function SummaryDocument({ selectedDocument }: { selectedDocument: DocumentSelection | null }) {
    
    const [pageSummary, setPageSummary] = useState<string | null>(null);
    const [loading, setLoading] = useState<boolean>(false);

    // Fetches the page summary from backend cache if one exists
    async function fetchPageSummaryFromCache(): Promise<string | null> {
        if (selectedDocument) {
            try {
                const response = await fetch ("http://localhost:8000/documents/" + selectedDocument.document.id + "/summary/" + selectedDocument.pageNumber);
            
                if (!response.ok) {
                    throw new Error(`Error whilst fetching page summary from cache. Status: ${response.status}`);
                }

                const data = await response.json();

                if (data['cached']) {
                    console.log("Summary fetched from cache.");
                    return data['page-summary'];
                } 
            } catch (error) {
                console.error('Error fetching page summary from cache:', error);
                return null;
            }
            return null;
        }
        return null;
    }

    // Generates a page summary if there is not a cached one available
    async function generatePageSummary(): Promise<string | null> {
        if (selectedDocument) {
            try {
                const response = await fetch ('http://localhost:8000/documents/' + selectedDocument.document.id + '/summary/' + selectedDocument.pageNumber, {
                    method: 'POST',
                });

                if (!response.ok) {
                    throw new Error(`Error whilst generating page summary. Status: ${response.status}`);
                }

                const data = await response.json();
                return data['page-summary'];
            } catch (error) {
                console.error('Error generating page summary:', error);
                return null;
            }
        }
        return null;
    }

    // Fetch page summary with 1.5 second delay.
    // In future ensure cancelling of previous fetch in backend
    useEffect(() => {
        let timeout: ReturnType<typeof setTimeout>;

        // Tracks cancellation of fetch operations to prevent unnecessary updates
        let cancelled = false;

        setPageSummary(null);

        async function checkAndFetchSummary() {
            if (selectedDocument) {
                const cachedSummary = await fetchPageSummaryFromCache();

                if (cancelled) return;

                if (!cachedSummary) {
                    setLoading(true);

                    // Creates a delay before generating the summary
                    // Prevents unneccesary calls if user is rapidly moving between pages
                    timeout = setTimeout(async function() {
                        const page_summary = await generatePageSummary();

                        if (cancelled) return;

                        setPageSummary(page_summary);
                        setLoading(false);
                    }, 1500);
                } else {
                    // Sets the summary if already cached
                    setPageSummary(cachedSummary);
                    setLoading(false);
                }
            }
        }

        checkAndFetchSummary();

        // Cleanup function to clear the timeout if the component unmounts or selectedPdf changes
        return () => { cancelled = true; clearTimeout(timeout); }; 
    }, [selectedDocument]);
    
    return (
        <>
        <h3>Page Summary</h3>
        <div className="summary-container">
        {loading && <p>Loading summary...</p>}
        {!loading && !pageSummary && <p>No summary available for this page.</p>}
        {!loading && pageSummary && 
        
        
            <Markdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
                {pageSummary}
            </Markdown>
}
        </div>
        
        </>
    )
}