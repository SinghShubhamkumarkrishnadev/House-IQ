# HouseIQ Predictor — Frontend

A production-grade React frontend for the House Price Prediction system.
Built with Vite + React 18, zero UI-library dependencies.

---

## 📁 Project Structure

```
frontend/
├── index.html
├── vite.config.js
├── package.json
├── README.md
└── src/
    ├── App.jsx
    ├── main.jsx
    ├── styles.css
    ├── components/
    │   ├── Navbar.jsx
    │   ├── PredictionForm.jsx
    │   ├── LocationDropdown.jsx
    │   ├── ResultCard.jsx
    │   └── Loader.jsx
    ├── hooks/
    │   └── useLocations.js
    ├── pages/
    │   └── Home.jsx
    └── services/
        └── api.js
```

---

## ⚙️ Prerequisites

| Tool | Version |
|------|---------|
| Node.js | ≥ 18.x |
| npm | ≥ 9.x |

---

## 🚀 Getting Started

### 1. Install dependencies

```bash
npm install
```

### 2. Configure the backend URL

Create a `.env` file in the project root (same level as `package.json`):

```env
VITE_API_BASE_URL=http://localhost:5000
```

> Change the URL to point to wherever your Flask/FastAPI backend is running.

### 3. Start the dev server

```bash
npm run dev
```

The app will open at **http://localhost:3000**

---

## 🏗️ Production Build

```bash
npm run build       # outputs to /dist
npm run preview     # preview the production build locally
```

---

## 🔌 Backend API Contract

### `GET /locations`

Returns the list of available locations.

**Response (either format is supported):**
```json
["Whitefield", "Koramangala", "Indiranagar", "Other"]
// or
{ "locations": ["Whitefield", "Koramangala", ...] }
```

---

### `POST /predict`

Sends property details and returns a price estimate.

**Request body:**
```json
{
  "location": "Koramangala",
  "bhk": 2,
  "total_sqft": 1200,
  "bath": 2,
  "balcony": 1
}
```

**Response:**
```json
{ "predicted_price": 75.32 }
```

> `predicted_price` should be in **Lakhs** (INR). Values ≥ 100 Lakhs are automatically displayed as Crores.

---

## ✅ Features

- **Dynamic location dropdown** — fetched from backend, sorted alphabetically, "Other" last
- **Full validation** — all fields required, range checks, inline error messages
- **Loading states** — button disabled + spinner during API call
- **Error handling** — API failures shown in banner; location load errors surfaced
- **Result card** — animated reveal with formatted price and input summary
- **Accessible** — ARIA labels, roles, live regions
- **Responsive** — works on mobile (≥ 320px)

---

## 🎨 Tech Decisions

| Choice | Reason |
|--------|--------|
| Vite | Fastest dev server, instant HMR |
| React 18 | Concurrent features, Strict Mode |
| Pure CSS (no Tailwind/styled-components) | Zero runtime overhead, full control |
| Google Fonts (Fraunces + DM Sans) | Premium editorial feel |
| No React Router | Single-page app, no routing needed |

---

## 🧪 Local Mock (no backend)

To test the UI without a running backend, temporarily replace `src/services/api.js` with:

```js
export async function fetchLocations() {
  await new Promise(r => setTimeout(r, 800));
  return ['Whitefield', 'Koramangala', 'Indiranagar', 'Hebbal', 'HSR Layout', 'Other'];
}

export async function predictPrice(payload) {
  await new Promise(r => setTimeout(r, 1200));
  return { predicted_price: 72.5 };
}
```