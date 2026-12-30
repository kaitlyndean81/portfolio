import Categories from './dashboard/pages/Categories'
import Tags from './dashboard/pages/Tags'
import {
  BrowserRouter,
  Routes,
  Route,
  NavLink,
  Outlet,
} from 'react-router-dom'

import './App.css'
import './dashboard/styles/dashboard.css'

import Home from './pages/Home'
import About from './pages/About'
import Certifications from './pages/Certifications'
import Learning from './pages/Learning'
import Contact from './pages/Contact'

import DashboardLayout from './dashboard/components/DashboardLayout'
import Overview from './dashboard/pages/Overview'
import Articles from './dashboard/pages/Articles'
import Trash from './dashboard/pages/Trash'
import ArticleEditor from './dashboard/pages/ArticleEditor'


function PublicLayout() {
  return (
    <>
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
        <Outlet />
      </main>

      <footer className="site-footer">
        <p>
          © {new Date().getFullYear()} Kaitlyn Dean. All rights reserved.
        </p>
      </footer>
    </>
  )
}

function DashboardSection({ title }: { title: string }) {
  return (
    <section className="dashboard-page-heading">
      <span className="eyebrow">Writing studio</span>
      <h1>{title}</h1>
      <p>This section is being prepared.</p>
    </section>
  )
}

function App() {
  return (
    <BrowserRouter basename={import.meta.env.BASE_URL}>
      <Routes>
        {/* Public portfolio */}
        <Route element={<PublicLayout />}>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route
            path="/certifications"
            element={<Certifications />}
          />
          <Route path="/learning" element={<Learning />} />
          <Route path="/contact" element={<Contact />} />
        </Route>

        {/* Writing dashboard */}
        <Route path="/dashboard" element={<DashboardLayout />}>
          <Route index element={<Overview />} />

          {/* Article management */}
          <Route path="articles" element={<Articles />} />
          <Route path="trash" element={<Trash />} />
          <Route
            path="articles/:id"
            element={<ArticleEditor />}
          />

          {/* Other dashboard sections */}
          <Route path="categories" element={<Categories />} />
<Route path="tags" element={<Tags />} />
          <Route
            path="analytics"
            element={<DashboardSection title="Analytics" />}
          />
          <Route
            path="notifications"
            element={<DashboardSection title="Notifications" />}
          />
          <Route
            path="settings"
            element={<DashboardSection title="Settings" />}
          />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
