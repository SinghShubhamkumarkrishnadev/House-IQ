// ============================================================
//  App.jsx  — Simple hash-based router (no react-router dep)
// ============================================================

import { useState, useEffect } from 'react';
import Navbar  from './components/Navbar';
import Home    from './pages/Home';
import About   from './pages/About';
import Contact from './pages/Contact';
import './styles.css';

function getPage() {
  const hash = window.location.hash.replace('#', '') || 'home';
  return ['home', 'about', 'contact'].includes(hash) ? hash : 'home';
}

export default function App() {
  const [page, setPage] = useState(getPage);

  useEffect(() => {
    const onHash = () => {
      setPage(getPage());
      window.scrollTo({ top: 0, behavior: 'smooth' });
    };
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);

  return (
    <>
      <Navbar currentPage={page} />
      {page === 'home'    && <Home />}
      {page === 'about'   && <About />}
      {page === 'contact' && <Contact />}
    </>
  );
}