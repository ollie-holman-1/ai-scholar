type TextSelection = {
    text: string;
    coordinates: DOMRect
}

export default function SelectionToolbar( { textSelection }: { textSelection : TextSelection }) {
    const leftPos = textSelection.coordinates.x + (textSelection.coordinates.width / 2)
    
    return (
        <div className="selection-toolbar" style={{
            left: leftPos,
            top: textSelection.coordinates.y,
            transform: 'translate(-50%, calc(-100% - 6px))'
        }}>
            <div className="selection-option">
                <button>
                    Clarify
                </button>
            </div>
        </div>
    )
}