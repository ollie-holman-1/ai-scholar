import '../styles/components/Modal.css';

import type { RefObject } from "react"

import { X } from 'lucide-react';

export default function Modal(
    { 
        modalRef,
        title,
        text,
        children
    }
    :
    {
        modalRef: RefObject<HTMLDialogElement | null>,
        title: string,
        text: string,
        children: React.ReactNode

    }
) {
    return (
        <dialog className="modal" ref={modalRef}>
            <div className="modal-content">
                <div className="modal-top">
                    <h3 className="modal-title">{title}</h3>
                    <div className="modal-close-icon" onClick={() => {modalRef?.current?.close()}}>
                        <X width={18} strokeWidth={1.75} />
                    </div>
                </div>

                <div className="modal-middle">
                    <p className="modal-text">{text}</p>

                    <div className="modal-input">
                        {children}
                    </div>
                </div>
            </div>
            
        </dialog>
    )
}