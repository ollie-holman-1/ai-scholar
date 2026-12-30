import { useRef } from 'react';
import { useState } from 'react';
import type { UploadDocumentProps } from '../../types';

import { uploadDocument } from '../../api/documents';

import { Upload, FileText } from 'lucide-react';

import '../../styles/components/documents/UploadDocument.css';

// Component to handle the upload of PDF files to the backend
export default function UploadDocument({onUploadSuccess}: UploadDocumentProps) {

    // Stores the reference to the file input element
    const fileInputRef = useRef<HTMLInputElement | null>(null);

    // Tracks state for design changes
    const [selectedFile, setSelectedFile] = useState<File | undefined>(undefined);

    const selectedFileText = selectedFile ? selectedFile.name : '';
    
    async function handleFileUpload() {
        if (!selectedFile) {
            console.error('No file selected for upload.');
            return;
        }

        const formData = new FormData();
        formData.append('file', selectedFile);

        try {
            const uploadedDocument = await uploadDocument(formData);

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
            <div className="upload-document-container">
                <input ref={fileInputRef} type="file" name="pdf" onChange={(e) => {
                    const file = e.target.files?.[0];

                    setSelectedFile(file);
                }} />

                {!selectedFile && 
                <button className="action-button" onClick={() => fileInputRef.current?.click()}>
                    <Upload width={16} strokeWidth={1.75}/> Upload Document
                </button>
                }

                { selectedFile && 
                <>
                <div className="selected-page" id="selected-document">
                    <div className="icon selected-page-icon">
                        <FileText width={18} strokeWidth={1.75}/>
                    </div>
                    <div className="selected-page-details">
                        <span className="selected-page-title">{selectedFileText}</span>
                        <span className="selected-page-number">Ready for upload</span>
                    </div>
                </div>

                <div className="action-buttons">
                    <button className="action-button" id="confirm-upload-button" onClick={handleFileUpload}>
                        Upload
                    </button>

                    <button className="action-button" id="cancel-upload-button" onClick={() => setSelectedFile(undefined)}>
                        Cancel Upload
                    </button>
                </div>
                </>
            }
            </div>


            
        </>
    )
}