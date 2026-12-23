import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import '@fontsource-variable/instrument-sans'
import '@fontsource/jetbrains-mono/500.css'
import './styles.css'

document.documentElement.classList.add('js')
ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
)
