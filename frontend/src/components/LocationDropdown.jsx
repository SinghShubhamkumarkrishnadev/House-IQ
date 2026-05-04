// ============================================================
//  components/LocationDropdown.jsx
// ============================================================

/**
 * @param {{
 *   locations: string[],
 *   value: string,
 *   onChange: (val: string) => void,
 *   error?: string,
 *   loading?: boolean,
 * }} props
 */
export default function LocationDropdown({ locations, value, onChange, error, loading }) {
  return (
    <div className="field-group">
      <label className="field-label" htmlFor="location-select">Location</label>

      <div className="input-wrap">
        {/* Map pin icon */}
        <span className="input-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
            <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7z"/>
            <circle cx="12" cy="9" r="2.5"/>
          </svg>
        </span>

        <select
          id="location-select"
          className={`field-select${error ? ' error' : ''}`}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          disabled={loading}
          aria-invalid={!!error}
          aria-describedby={error ? 'location-error' : undefined}
        >
          <option value="" disabled>
            {loading ? 'Loading locations…' : 'Select a location'}
          </option>

          {locations.map((loc) => (
            <option key={loc} value={loc}>
              {loc}
            </option>
          ))}
        </select>

        {/* Chevron icon */}
        <span className="select-arrow" aria-hidden="true">
          <svg viewBox="0 0 24 24" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <polyline points="6 9 12 15 18 9"/>
          </svg>
        </span>
      </div>

      {error && (
        <span className="field-error" id="location-error" role="alert">
          <svg viewBox="0 0 24 24" width="12" height="12" stroke="currentColor" fill="none"
            strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
            <circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/>
            <line x1="12" y1="16" x2="12.01" y2="16"/>
          </svg>
          {error}
        </span>
      )}
    </div>
  );
}