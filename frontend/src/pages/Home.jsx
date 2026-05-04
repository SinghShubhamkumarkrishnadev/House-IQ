// ============================================================
//  pages/Home.jsx
// ============================================================

import { useState } from 'react';
import PredictionForm from '../components/PredictionForm';
import ResultCard from '../components/ResultCard';
import useLocations from '../hooks/useLocations';
import { predictPrice } from '../services/api';

export default function Home() {
  const { locations, loading: locationsLoading, error: locationsError } = useLocations();

  const [predicting, setPredicting] = useState(false);
  const [apiError,   setApiError]   = useState(null);
  const [result,     setResult]     = useState(null);
  const [lastInputs, setLastInputs] = useState(null);

  async function handlePredict(payload) {
    try {
      setPredicting(true);
      setApiError(null);
      setResult(null);

      const data = await predictPrice(payload);
      setResult(data);
      setLastInputs({
        location:   payload.location,
        bhk:        payload.bhk,
        total_sqft: payload.total_sqft,
        bath:       payload.bath,
        balcony:    payload.balcony,
      });

      // Smooth scroll to result after short delay
      setTimeout(() => {
        document.getElementById('result-section')?.scrollIntoView({
          behavior: 'smooth', block: 'start',
        });
      }, 100);
    } catch (err) {
      setApiError(err.message || 'Prediction failed. Please try again.');
    } finally {
      setPredicting(false);
    }
  }

  return (
    <main className="page-wrapper">
      <div className="content-stack">
        {/* ── Form Card ── */}
        <div className="card" style={{ animationDelay: '0ms' }}>
          <div className="card-header">
            {/* House icon */}
            <div className="card-icon-wrap" aria-hidden="true">
              <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                <path d="M3 9.5L12 3l9 6.5V21a1 1 0 01-1 1H4a1 1 0 01-1-1V9.5z"/>
                <path d="M9 22V12h6v10"/>
              </svg>
            </div>

            <h1 className="card-title">HouseIQ Predictor</h1>
            <p className="card-subtitle">
              Get an instant ML-powered estimate for any property in Bengaluru.
            </p>
          </div>

          <div className="card-body">
            <div className="form-divider" aria-hidden="true" />

            <PredictionForm
              locations={locations}
              locationsLoading={locationsLoading}
              locationsError={locationsError}
              onSubmit={handlePredict}
              loading={predicting}
              apiError={apiError}
            />
          </div>
        </div>

        {/* ── Result Card ── */}
        <div id="result-section" aria-live="polite" aria-atomic="true">
          <ResultCard result={result} inputs={lastInputs} />
        </div>
      </div>
    </main>
  );
}