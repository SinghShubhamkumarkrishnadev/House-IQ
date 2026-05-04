// ============================================================
//  services/api.js
//  Centralised API calls for HouseIQ Predictor
// ============================================================

const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

/**
 * Generic fetch wrapper with error handling.
 */
async function request(path, options = {}) {
  const url = `${BASE_URL}${path}`;

  const response = await fetch(url, {
    headers: { 'Content-Type': 'application/json', ...options.headers },
    ...options,
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(
      errorData.message || `Request failed with status ${response.status}`
    );
  }

  return response.json();
}

// ------------------------------------------------------------------
//  GET /locations
//  Returns: string[]  — list of location names
// ------------------------------------------------------------------
export async function fetchLocations() {
  const data = await request('/locations');

  // Normalise response — backend may return { locations: [...] } or [...]
  const raw = Array.isArray(data) ? data : data.locations ?? [];

  // Sort alphabetically, put "other" at the end
  return [...raw]
    .filter(Boolean)
    .sort((a, b) => {
      if (a.toLowerCase() === 'other') return 1;
      if (b.toLowerCase() === 'other') return -1;
      return a.localeCompare(b);
    });
}

// ------------------------------------------------------------------
//  POST /predict
//  Payload: { location, total_sqft, bhk, bath, balcony }
//  Returns: { predicted_price: number }   (price in Lakhs)
// ------------------------------------------------------------------
export async function predictPrice(payload) {
  return request('/predict', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
}