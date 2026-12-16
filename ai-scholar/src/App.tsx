import { useState } from 'react'
import './App.css'

import UploadPDF from './components/UploadPDF';

function App() {
  return (
    <>
      <div className="page-container">
        <div className="header">
          <h1>Header</h1>
        </div>
        <div className="panel-container">
          <div className="left-panel">
            <UploadPDF />
          </div>
        <div className="middle-panel">
          
        </div>
        <div className="right-panel">
          
        </div>
        </div>
        
        
      </div>
    </>
  )
}

export default App
