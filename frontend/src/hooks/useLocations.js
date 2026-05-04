// ============================================================
//  hooks/useLocations.js
//  Fetches location list from backend on mount.
// ============================================================

import { useState, useEffect } from 'react';
import { fetchLocations } from '../services/api';

/**
 * @returns {{ locations: string[], loading: boolean, error: string|null }}
 */
export default function useLocations() {
  const [locations, setLocations] = useState([]);
  const [loading, setLoading]     = useState(true);
  const [error, setError]         = useState(null);

  useEffect(() => {
    let cancelled = false;

    async function load() {
      try {
        setLoading(true);
        setError(null);
        const data = await fetchLocations();
        if (!cancelled) setLocations(data);
      } catch (err) {
        if (!cancelled) setError(err.message || 'Failed to load locations.');
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    load();
    return () => { cancelled = true; };
  }, []);

  return { locations, loading, error };
}