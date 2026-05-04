// ============================================================
//  components/PredictionForm.jsx
// ============================================================

import { useState } from 'react';
import LocationDropdown from './LocationDropdown';
import Loader from './Loader';

// ── SVG icon helpers ───────────────────────────────────────
function BedIcon() {
  return (
    <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
      <path d="M2 9V19M2 9h20M2 9V7a2 2 0 012-2h3M22 19V9M22 19H2M6 9V5"/>
      <path d="M9 5h10a2 2 0 012 2v2"/>
      <rect x="5" y="11" width="4" height="4" rx="1"/>
      <rect x="15" y="11" width="4" height="4" rx="1"/>
    </svg>
  );
}

function SquareIcon() {
  return (
    <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
      <rect x="3" y="3" width="18" height="18" rx="2"/>
      <path d="M9 3v18M3 9h18"/>
    </svg>
  );
}

function ShowerIcon() {
  return (
    <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
      <path d="M4 12h16M4 12a4 4 0 00-4 4v2h24v-2a4 4 0 00-4-4M4 12V6a4 4 0 018 0"/>
      <line x1="6" y1="20" x2="6" y2="22"/>
      <line x1="10" y1="20" x2="10" y2="22"/>
      <line x1="14" y1="20" x2="14" y2="22"/>
      <line x1="18" y1="20" x2="18" y2="22"/>
    </svg>
  );
}

function BalconyIcon() {
  return (
    <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
      <rect x="2" y="14" width="20" height="2" rx="1"/>
      <line x1="6" y1="14" x2="6" y2="20"/>
      <line x1="12" y1="14" x2="12" y2="20"/>
      <line x1="18" y1="14" x2="18" y2="20"/>
      <path d="M4 14V8a2 2 0 012-2h12a2 2 0 012 2v6"/>
    </svg>
  );
}

function AlertIcon() {
  return (
    <svg viewBox="0 0 24 24" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <circle cx="12" cy="12" r="10"/>
      <line x1="12" y1="8" x2="12" y2="12"/>
      <line x1="12" y1="16" x2="12.01" y2="16"/>
    </svg>
  );
}

// ── Validation ────────────────────────────────────────────
const INITIAL_FORM = { location: '', bhk: '', total_sqft: '', bath: '', balcony: '' };
const INITIAL_ERRORS = { location: '', bhk: '', total_sqft: '', bath: '', balcony: '' };

function validateForm(values) {
  const errors = { ...INITIAL_ERRORS };
  let valid = true;

  if (!values.location) {
    errors.location = 'Please select a location.';
    valid = false;
  }

  const bhk = Number(values.bhk);
  if (!values.bhk) {
    errors.bhk = 'BHK is required.';
    valid = false;
  } else if (!Number.isInteger(bhk) || bhk < 1 || bhk > 10) {
    errors.bhk = 'Enter a valid BHK (1–10).';
    valid = false;
  }

  const sqft = Number(values.total_sqft);
  if (!values.total_sqft) {
    errors.total_sqft = 'Total sqft is required.';
    valid = false;
  } else if (isNaN(sqft) || sqft < 100 || sqft > 50000) {
    errors.total_sqft = 'Enter sqft between 100 and 50,000.';
    valid = false;
  }

  const bath = Number(values.bath);
  if (!values.bath) {
    errors.bath = 'Bath count is required.';
    valid = false;
  } else if (!Number.isInteger(bath) || bath < 1 || bath > 10) {
    errors.bath = 'Enter a valid bath count (1–10).';
    valid = false;
  }

  const balcony = Number(values.balcony);
  if (values.balcony === '') {
    errors.balcony = 'Balcony count is required.';
    valid = false;
  } else if (!Number.isInteger(balcony) || balcony < 0 || balcony > 5) {
    errors.balcony = 'Enter 0–5 balconies.';
    valid = false;
  }

  return { errors, valid };
}

// ── FieldError helper ──────────────────────────────────────
function FieldError({ message }) {
  if (!message) return null;
  return (
    <span className="field-error" role="alert">
      <svg width="12" height="12" viewBox="0 0 24 24" stroke="currentColor" fill="none"
        strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
        <circle cx="12" cy="12" r="10"/>
        <line x1="12" y1="8" x2="12" y2="12"/>
        <line x1="12" y1="16" x2="12.01" y2="16"/>
      </svg>
      {message}
    </span>
  );
}

// ── NumberInput helper ─────────────────────────────────────
function NumberInput({ id, label, icon, suffix, value, onChange, error, placeholder, min, max }) {
  return (
    <div className="field-group">
      <label className="field-label" htmlFor={id}>{label}</label>
      <div className="input-wrap">
        <span className="input-icon" aria-hidden="true">{icon}</span>
        <input
          id={id}
          type="number"
          className={`field-input${suffix ? ' has-suffix' : ''}${error ? ' error' : ''}`}
          placeholder={placeholder}
          value={value}
          min={min}
          max={max}
          onChange={(e) => onChange(e.target.value)}
          aria-invalid={!!error}
          aria-describedby={error ? `${id}-error` : undefined}
        />
        {suffix && <span className="field-suffix" aria-hidden="true">{suffix}</span>}
      </div>
      <FieldError message={error} />
    </div>
  );
}

// ── PredictionForm ─────────────────────────────────────────
/**
 * @param {{
 *   locations: string[],
 *   locationsLoading: boolean,
 *   locationsError: string | null,
 *   onSubmit: (payload: object) => void,
 *   loading: boolean,
 *   apiError: string | null,
 * }} props
 */
export default function PredictionForm({
  locations,
  locationsLoading,
  locationsError,
  onSubmit,
  loading,
  apiError,
}) {
  const [form, setForm]     = useState(INITIAL_FORM);
  const [errors, setErrors] = useState(INITIAL_ERRORS);

  function setField(key) {
    return (value) => {
      setForm((prev) => ({ ...prev, [key]: value }));
      if (errors[key]) setErrors((prev) => ({ ...prev, [key]: '' }));
    };
  }

  function handleSubmit(e) {
    e.preventDefault();
    const { errors: nextErrors, valid } = validateForm(form);
    setErrors(nextErrors);
    if (!valid) return;

    onSubmit({
      location:    form.location,
      bhk:         Number(form.bhk),
      total_sqft:  Number(form.total_sqft),
      bath:        Number(form.bath),
      balcony:     Number(form.balcony),
    });
  }

  return (
    <form onSubmit={handleSubmit} noValidate aria-label="House price prediction form">
      {/* API error banner */}
      {apiError && (
        <div className="error-banner" role="alert">
          <AlertIcon />
          <span>{apiError}</span>
        </div>
      )}

      {/* Locations fetch error */}
      {locationsError && !locationsLoading && (
        <div className="error-banner" role="alert">
          <AlertIcon />
          <span>Could not load locations: {locationsError}</span>
        </div>
      )}

      <div className="form-fields">
        {/* 1. Location */}
        <LocationDropdown
          locations={locations}
          value={form.location}
          onChange={setField('location')}
          error={errors.location}
          loading={locationsLoading}
        />

        {/* 2. BHK */}
        <NumberInput
          id="bhk"
          label="BHK"
          icon={<BedIcon />}
          value={form.bhk}
          onChange={setField('bhk')}
          error={errors.bhk}
          placeholder="e.g. 2"
          min={1}
          max={10}
        />

        {/* 3. Total Sqft */}
        <NumberInput
          id="total_sqft"
          label="Total Sqft"
          icon={<SquareIcon />}
          suffix="sqft"
          value={form.total_sqft}
          onChange={setField('total_sqft')}
          error={errors.total_sqft}
          placeholder="e.g. 1200"
          min={100}
          max={50000}
        />

        {/* 4 & 5 — Bath + Balcony side by side */}
        <div className="field-grid">
          <NumberInput
            id="bath"
            label="Bath"
            icon={<ShowerIcon />}
            value={form.bath}
            onChange={setField('bath')}
            error={errors.bath}
            placeholder="e.g. 2"
            min={1}
            max={10}
          />
          <NumberInput
            id="balcony"
            label="Balcony"
            icon={<BalconyIcon />}
            value={form.balcony}
            onChange={setField('balcony')}
            error={errors.balcony}
            placeholder="e.g. 1"
            min={0}
            max={5}
          />
        </div>
      </div>

      {/* Submit */}
      <button
        type="submit"
        className="btn-predict"
        disabled={loading || locationsLoading}
        aria-busy={loading}
      >
        {loading ? (
          <>
            <Loader size={18} color="white" />
            Predicting…
          </>
        ) : (
          <>
            <svg viewBox="0 0 24 24" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"
              aria-hidden="true">
              <path d="M3 12h18M13 6l6 6-6 6"/>
            </svg>
            Predict Price
          </>
        )}
      </button>
    </form>
  );
}