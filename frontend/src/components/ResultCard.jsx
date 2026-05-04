// ============================================================
//  components/ResultCard.jsx
//  Displayed once a prediction has been returned.
// ============================================================

/**
 * Formats a raw predicted value (in Lakhs) into a human-friendly string.
 * e.g. 75.3 → "75.3 Lakhs"  |  130 → "1.3 Crores"
 */
function formatPrice(valueLakhs) {
  if (valueLakhs >= 100) {
    const crores = (valueLakhs / 100).toFixed(2).replace(/\.?0+$/, '');
    return { amount: crores, unit: 'Crores' };
  }
  const lakhs = valueLakhs.toFixed(1).replace(/\.?0+$/, '');
  return { amount: lakhs, unit: 'Lakhs' };
}

/**
 * @param {{
 *   result: { predicted_price: number } | null,
 *   inputs: { location: string, bhk: string, total_sqft: string, bath: string, balcony: string }
 * }} props
 */
export default function ResultCard({ result, inputs }) {
  if (!result) return null;

  const { amount, unit } = formatPrice(result.predicted_price);

  return (
    <div className="result-card" role="region" aria-label="Prediction result" aria-live="polite">
      <div className="result-inner">
        {/* Status badge */}
        <div>
          <span className="result-badge">
            <span className="result-badge-dot" aria-hidden="true" />
            Estimate Ready
          </span>
        </div>

        {/* Label */}
        <p className="result-label">Estimated House Price</p>

        {/* Price hero */}
        <p className="result-price">
          ₹{amount}
          <span className="result-price-unit">{unit}</span>
        </p>

        <p className="result-sub">
          Based on current Bengaluru real estate data
        </p>

        <div className="result-divider" aria-hidden="true" />

        {/* Summary of inputs */}
        <div className="result-details" role="list">
          <div className="result-detail-item" role="listitem">
            <span className="result-detail-label">Location</span>
            <span className="result-detail-value">{inputs.location}</span>
          </div>
          <div className="result-detail-item" role="listitem">
            <span className="result-detail-label">BHK</span>
            <span className="result-detail-value">{inputs.bhk}</span>
          </div>
          <div className="result-detail-item" role="listitem">
            <span className="result-detail-label">Area</span>
            <span className="result-detail-value">{inputs.total_sqft} sqft</span>
          </div>
          <div className="result-detail-item" role="listitem">
            <span className="result-detail-label">Bath</span>
            <span className="result-detail-value">{inputs.bath}</span>
          </div>
          <div className="result-detail-item" role="listitem">
            <span className="result-detail-label">Balcony</span>
            <span className="result-detail-value">{inputs.balcony}</span>
          </div>
        </div>
      </div>
    </div>
  );
}