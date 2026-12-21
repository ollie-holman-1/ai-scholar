import { useRef } from 'react';
import { useState } from 'react';
import type { UploadPDFProps } from '../../types';

// Component to handle the upload of PDF files to the backend
export default function UploadDocument({onUploadSuccess}: UploadPDFProps) {

    // Stores the reference to the file input element
    const fileInputRef = useRef<HTMLInputElement | null>(null);

    // Tracks state for design changes
    const [selectedFile, setSelectedFile] = useState<File | undefined>(undefined);
    const [hasUploaded, setHasUploaded] = useState(false);

    const selectedFileText = selectedFile ? selectedFile.name : 'No file selected';
    
    async function handleFileUpload() {
        const url = 'http://localhost:8000/upload_document';

        if (!selectedFile) {
            console.error('No file selected for upload.');
            return;
        }

        const formData = new FormData();
        formData.append('file', selectedFile);

        try {
            const response = await fetch(url, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();

            setHasUploaded(true);
            setSelectedFile(undefined);

            // Calls prop function to refresh the list of PDFs in parent component
            await onUploadSuccess();

            console.log('File uploaded successfully:', data);
        } catch (error) {
            console.error('Error uploading file:', error);
        }
    }

    return (
        <>
            <div className="upload-pdf-container">
                <input ref={fileInputRef} type="file" name="pdf" accept=".pdf" onChange={(e) => {
                    const file = e.target.files?.[0];

                    setHasUploaded(false);
                    setSelectedFile(file);
                }} />

                <span>{selectedFileText}</span>

                {hasUploaded && <p>File uploaded successfully!</p>}

                {!selectedFile && 
                <button className="upload-pdf-button"onClick={() => fileInputRef.current?.click()}>
                    Upload PDF
                </button>
                }

                { selectedFile && 
                <div className="action-buttons">
                    <button id="confirm-upload-button" onClick={handleFileUpload}>
                        Submit PDF
                    </button>

                    <button id="cancel-upload-button" onClick={() => setSelectedFile(undefined)}>
                        Cancel Upload
                    </button>
                </div>
            }
            </div>


            
        </>
    )
}