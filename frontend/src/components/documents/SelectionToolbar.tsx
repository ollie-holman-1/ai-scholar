import '../../styles/components/documents/SelectionToolbar.css';

type TextSelection = {
    text: string;
    coordinates: DOMRect
}

export default function SelectionToolbar( { textSelection, onClarify }: { textSelection : TextSelection, onClarify: (text: string) => void }) {
    const leftPos = textSelection.coordinates.x + (textSelection.coordinates.width / 2)

    function beginGenerateClarification() {
        // if (selectedDocument){
        //     try {
        //         const clarification = generateClarification(selectedDocument?.document.id, selectedDocument?.pageNumber, textSelection.text);
        //         console.log(`Clarification text: ${clarification}`)
        //     } catch {
        //         console.log("little error");
        //     }
        // }

        onClarify(textSelection.text);
        
    }
    
    return (
        <div className="selection-toolbar" style={{
            left: leftPos,
            top: textSelection.coordinates.y,
            transform: 'translate(-50%, calc(-100% - 6px))'
        }}>
            <div className="selection-option">
                <button onClick={beginGenerateClarification}>
                    Clarify
                </button>
            </div>
        </div>
    )
}