// ============================================================
//  components/Loader.jsx
//  Reusable spinner — shown inside the predict button or standalone.
// ============================================================

/**
 * @param {{ size?: number, color?: string }} props
 */
export default function Loader({ size = 18, color = 'currentColor' }) {
  return (
    <span
      className="spinner"
      role="status"
      aria-label="Loading"
      style={{
        width: size,
        height: size,
        borderColor: `${color}33`,
        borderTopColor: color,
      }}
    />
  );
}