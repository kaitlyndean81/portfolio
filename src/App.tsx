
import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom'
import './App.css'

import Home from './pages/Home'
import About from './pages/About'
import Certifications from './pages/Certifications'
import Learning from './pages/Learning'
import Contact from './pages/Contact'

function App() {
  return (
    <BrowserRouter basename={import.meta.env.BASE_URL}>
      <header className="site-header">
        <div className="header-inner">
          <NavLink to="/" className="site-logo">
            Kaitlyn Dean
          </NavLink>

          <nav className="main-navigation" aria-label="Main navigation">
            <NavLink to="/">Home</NavLink>
            <NavLink to="/about">About</NavLink>
            <NavLink to="/certifications">Certifications</NavLink>
            <NavLink to="/learning">Learning</NavLink>
            <NavLink to="/contact">Contact</NavLink>
          </nav>
        </div>
      </header>

      <main className="site-main">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/certifications" element={<Certifications />} />
          <Route path="/learning" element={<Learning />} />
          <Route path="/contact" element={<Contact />} />
        </Routes>
      </main>

      <footer className="site-footer">
        <p>© {new Date().getFullYear()} Kaitlyn Dean. All rights reserved.</p>
      </footer>
    </BrowserRouter>
  )
}

export default App
