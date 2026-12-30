import '../styles/components/Navigation.css';

import { NavLink } from "react-router";
import { GraduationCap, Files, Layers } from 'lucide-react';

export function Navigation() {
    return (
        <div className="nav-container">
            <div className="nav-header">
                <div className="nav-logo">
                    <GraduationCap />
                </div>
                <span>Scholar</span>
            </div>

            <span className="secondary-text">WORKSPACE</span>

            <div className="nav-options">
                <NavLink to="/" className="nav-link">
                    <div className="nav-section">
                        <div className="nav-icon">
                            <Files width={20} strokeWidth={1.75}/>
                        </div>
                        <div className="nav-option-text">Documents</div>
                    </div>
                </NavLink>

                <NavLink to="/flashcards" className="nav-link">
                    <div className="nav-section">
                        <div className="nav-icon">
                            <Layers width={20} strokeWidth={1.75}/>
                        </div>
                        <div className="nav-option-text">Flashcards</div>
                    </div>
                </NavLink>
            </div>
            
        </div>
    )
}