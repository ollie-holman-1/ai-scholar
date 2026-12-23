import { useRef } from 'react';
import { useState } from 'react';
import type { UploadDocumentProps } from '../../types';

import { uploadDocument } from '../../api/documents';

// Component to handle the upload of PDF files to the backend
export default function UploadDocument({onUploadSuccess}: UploadDocumentProps) {

    // Stores the reference to the file input element
    const fileInputRef = useRef<HTMLInputElement | null>(null);

    // Tracks state for design changes
    const [selectedFile, setSelectedFile] = useState<File | undefined>(undefined);
    const [hasUploaded, setHasUploaded] = useState(false);

    const selectedFileText = selectedFile ? selectedFile.name : 'No file selected';
    
    async function handleFileUpload() {
        if (!selectedFile) {
            console.error('No file selected for upload.');
            return;
        }

        const formData = new FormData();
        formData.append('file', selectedFile);

        try {
            const uploadedDocument = await uploadDocument(formData);

            setHasUploaded(true);
            setSelectedFile(undefined);

            // Calls prop function to refresh the list of PDFs in parent component
            await onUploadSuccess();

            console.log('File uploaded successfully:', uploadedDocument.document_id);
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
                    Upload Document
                </button>
                }

                { selectedFile && 
                <div className="action-buttons">
                    <button id="confirm-upload-button" onClick={handleFileUpload}>
                        Submit Document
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