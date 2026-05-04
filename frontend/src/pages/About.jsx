// ============================================================
//  pages/About.jsx
//  Details sourced from: House Rent & Price Prediction (HouseIQ Predictor)
//  Final Year Project Report — Singh Shubham Kumar Krishnadev (220220131121)
//  Government Engineering College, Patan | GTU, Ahmedabad | May 2026
// ============================================================

export default function About() {
  const models = [
    { name: 'Linear Regression',  score: 0.89, color: '#60a5fa', best: true},
    { name: 'Decision Tree',      score: 0.78, color: '#34d399' },
    { name: 'Random Forest',      score: 0.87, color: '#a78bfa' },
    { name: 'Gradient Boosting',  score: 0.88, color: '#2563eb',},
  ];

  const techStack = [
    { name: 'React.js',     role: 'Frontend UI',          icon: '⚛️' },
    { name: 'FastAPI',      role: 'Backend Framework',     icon: '⚡' },
    { name: 'Python',       role: 'Core Language',         icon: '🐍' },
    { name: 'Scikit-learn', role: 'ML Models',             icon: '🤖' },
    { name: 'Pandas',       role: 'Data Processing',       icon: '🐼' },
    { name: 'Kaggle',       role: 'Dataset Source',        icon: '📊' },
  ];

  const pipeline = [
    { step: '01', title: 'Data Collection',     desc: 'Bangalore housing dataset sourced from Kaggle with features like location, BHK, sqft, bath, and price.' },
    { step: '02', title: 'Data Cleaning',       desc: 'Removed null entries, duplicate records, and corrected inconsistencies in the raw dataset.' },
    { step: '03', title: 'Feature Engineering', desc: 'Selected key features — Location, BHK, Size, Bath, Balcony — and encoded categorical variables.' },
    { step: '04', title: 'Outlier Removal',     desc: 'Detected and removed extreme price or sqft values that would skew model training.' },
    { step: '05', title: 'Model Training',      desc: 'Trained Linear Regression, Decision Tree, Random Forest, and Gradient Boosting on the processed dataset.' },
    { step: '06', title: 'Deployment',          desc: 'Best model (Linear Regression, R²=0.89) integrated with FastAPI backend and React frontend.' },
  ];

  return (
    <main className="page-wrapper page-wrapper--wide">
      <div className="about-stack">

        {/* ── Hero ── */}
        <div className="card about-hero" style={{ animationDelay: '0ms' }}>
          <div className="card-body" style={{ padding: '40px 40px 36px' }}>
            <div className="about-hero-layout">
              <div className="about-hero-text">
                <span className="about-tag">Final Year B.E. Project · May 2026</span>
                <h1 className="about-title">HouseIQ Predictor</h1>
                <p className="about-lead">
                  A machine learning system that predicts house rent &amp; property prices in Bengaluru
                  using data-driven regression models and a full-stack React + FastAPI architecture.
                </p>
              </div>
              <div className="about-accuracy-badge">
                <span className="accuracy-value">89%</span>
                <span className="accuracy-label">R² Score</span>
                <span className="accuracy-sub">Linear Regression</span>
              </div>
            </div>
          </div>
        </div>

        {/* ── Project Details ── */}
        <div className="about-grid-2">
          {/* Left — Project info */}
          <div className="card" style={{ animationDelay: '60ms' }}>
            <div className="card-body">
              <h2 className="about-section-title">Project Details</h2>
              <div className="about-detail-rows">
                <div className="about-detail-row">
                  <span className="about-detail-label">Project Title</span>
                  <span className="about-detail-value">House Rent &amp; Price Prediction Using Machine Learning</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Student</span>
                  <span className="about-detail-value">Singh Shubham Kumar Krishnadev</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Enrollment No.</span>
                  <span className="about-detail-value about-mono">220220131121</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Degree</span>
                  <span className="about-detail-value">B.E. Computer Science &amp; Engineering (8th Sem)</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Institution</span>
                  <span className="about-detail-value">Government Engineering College, Patan</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">University</span>
                  <span className="about-detail-value">Gujarat Technological University, Ahmedabad</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Internal Guide</span>
                  <span className="about-detail-value">Prof. Chaudhary Harshad Laljibhai</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Head of Dept.</span>
                  <span className="about-detail-value">Dr. P.A. Barot</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Duration</span>
                  <span className="about-detail-value">12 Weeks · Jan 16 – Apr 16, 2026</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Company</span>
                  <span className="about-detail-value">La Net Team Software Solutions Pvt. Ltd., Surat</span>
                </div>
                <div className="about-detail-row">
                  <span className="about-detail-label">Company Mentor</span>
                  <span className="about-detail-value">Mr. Akshay Jain</span>
                </div>
              </div>
            </div>
          </div>

          {/* Right — Abstract */}
          <div className="card" style={{ animationDelay: '90ms' }}>
            <div className="card-body">
              <h2 className="about-section-title">Abstract</h2>
              <p className="about-para">
                HouseIQ Predictor is a modern ML-based system designed to predict house rent and property
                prices accurately. The system analyzes factors such as location, size, number of rooms, and
                amenities to estimate housing prices effectively.
              </p>
              <p className="about-para">
                Multiple machine learning algorithms — Linear Regression, Decision Tree, Random Forest, and
                Gradient Boosting — are implemented and compared. Linear Regression emerged as the best
                model with an R² score of <strong>0.89</strong>, and was selected for final deployment.
              </p>
              <p className="about-para">
                The system follows a decoupled full-stack architecture: a <strong>React.js</strong> frontend
                communicates with a <strong>FastAPI</strong> backend, which bridges to the
                <strong> Scikit-learn</strong> ML model trained on the Kaggle Bangalore Housing Dataset.
              </p>
              <p className="about-para" style={{ marginBottom: 0 }}>
                The project demonstrates data-driven decision making in real estate — assisting buyers,
                sellers, and analysts through instant, automated property valuations.
              </p>
            </div>
          </div>
        </div>

        {/* ── Model Performance ── */}
        <div className="card" style={{ animationDelay: '120ms' }}>
          <div className="card-body">
            <h2 className="about-section-title">Model Comparison (R² Score)</h2>
            <p className="about-para" style={{ marginBottom: '28px' }}>
              Four regression models were trained and evaluated. Linear Regression was selected
              for production with the highest accuracy of 89%.
            </p>
            <div className="model-bars">
              {models.map((m) => (
                <div key={m.name} className={`model-bar-row${m.best ? ' model-bar-row--best' : ''}`}>
                  <div className="model-bar-meta">
                    <span className="model-bar-name">
                      {m.name}
                      {m.best && <span className="model-best-badge">Selected</span>}
                    </span>
                    <span className="model-bar-score">{(m.score * 100).toFixed(0)}%</span>
                  </div>
                  <div className="model-bar-track">
                    <div
                      className="model-bar-fill"
                      style={{ width: `${m.score * 100}%`, background: m.color }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* ── Tech Stack ── */}
        <div className="card" style={{ animationDelay: '150ms' }}>
          <div className="card-body">
            <h2 className="about-section-title">Technologies Used</h2>
            <div className="tech-grid">
              {techStack.map((t) => (
                <div key={t.name} className="tech-chip">
                  <span className="tech-icon">{t.icon}</span>
                  <div className="tech-info">
                    <span className="tech-name">{t.name}</span>
                    <span className="tech-role">{t.role}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* ── ML Pipeline ── */}
        <div className="card" style={{ animationDelay: '180ms' }}>
          <div className="card-body">
            <h2 className="about-section-title">ML Pipeline</h2>
            <div className="pipeline-steps">
              {pipeline.map((p, i) => (
                <div key={p.step} className="pipeline-step">
                  <div className="pipeline-step-num">{p.step}</div>
                  <div className="pipeline-step-body">
                    <p className="pipeline-step-title">{p.title}</p>
                    <p className="pipeline-step-desc">{p.desc}</p>
                  </div>
                  {i < pipeline.length - 1 && <div className="pipeline-connector" aria-hidden="true" />}
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* ── Methodology ── */}
        <div className="card" style={{ animationDelay: '210ms' }}>
          <div className="card-body">
            <h2 className="about-section-title">Design Methodology</h2>
            <p className="about-para">
              The project followed the <strong>Agile Software Development Lifecycle</strong>, divided
              into iterative phases: Requirement Gathering → Requirement Analysis → Design → Coding →
              Unit Testing → Acceptance Testing. Each sprint focused on a specific component —
              data preprocessing, model development, API integration, or frontend design — with
              continuous testing and improvements at every stage.
            </p>
            <p className="about-para" style={{ marginBottom: 0 }}>
              Development spanned <strong>12 weeks</strong> across January–April 2026 at
              La Net Team Software Solutions Pvt. Ltd., Surat, under the supervision of Mr. Akshay Jain.
            </p>
          </div>
        </div>

      </div>
    </main>
  );
}