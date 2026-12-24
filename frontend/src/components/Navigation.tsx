import '../navigation.css';

import { NavLink } from "react-router";

export function Navigation() {
    return (
        <div className="nav-container">
            <div className="nav-header">
                <div className="nav-logo"></div>
                <span>Scholar</span>
            </div>

            <span className="secondary-text">WORKSPACE</span>

            <div className="nav-options">
                <NavLink to="/" className="nav-link">
                    <div className="nav-section">
                        <div className="nav-icon"></div>
                        <div className="nav-option-text">Documents</div>
                    </div>
                </NavLink>

                <NavLink to="/flashcards" className="nav-link">
                    <div className="nav-section">
                        <div className="nav-icon"></div>
                        <div className="nav-option-text">Flashcards</div>
                    </div>
                </NavLink>
            </div>
            
        </div>
    )
}