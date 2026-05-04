// ============================================================
//  components/Navbar.jsx
// ============================================================

/**
 * @param {{ currentPage: 'home' | 'about' | 'contact' }} props
 */
export default function Navbar({ currentPage = 'home' }) {
  const links = [
    { id: 'home',    label: 'Home'    },
    { id: 'about',   label: 'About'   },
    { id: 'contact', label: 'Contact' },
  ];

  return (
    <nav className="navbar" role="navigation" aria-label="Main navigation">
      <div className="navbar-inner">
        {/* Brand */}
        <a href="#home" className="navbar-brand" aria-label="HouseIQ Predictor home">
          <div className="navbar-brand-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path d="M3 9.5L12 3l9 6.5V21a1 1 0 01-1 1H4a1 1 0 01-1-1V9.5z" />
              <path d="M9 22V12h6v10" fill="rgba(255,255,255,0.35)" />
            </svg>
          </div>
          <span className="navbar-brand-text">HouseIQ Predictor</span>
        </a>

        {/* Nav links */}
        <ul className="navbar-links" role="list">
          {links.map(({ id, label }) => (
            <li key={id}>
              <a
                href={`#${id}`}
                className={currentPage === id ? 'active' : ''}
                aria-current={currentPage === id ? 'page' : undefined}
              >
                {label}
              </a>
            </li>
          ))}
        </ul>
      </div>
    </nav>
  );
}