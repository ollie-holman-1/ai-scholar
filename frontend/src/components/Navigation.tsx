import '../navigation.css';

import { NavLink } from "react-router";

export function Navigation() {
    return (
        <div className="nav-container">
            <div className="nav-logo">
                <span>AI Scholar</span>
            </div>

            <div className="nav-section">
                <NavLink to="/">
                    Documents
                </NavLink>
            </div>

            <div className="nav-section">
                <NavLink to="/flashcards">
                    Flashcards
                </NavLink>
            </div>
        </div>
    )
}