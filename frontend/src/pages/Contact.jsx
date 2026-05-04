// ============================================================
//  pages/Contact.jsx
// ============================================================

import { useState } from 'react';

function InfoCard({ icon, title, lines, link, linkLabel, delay }) {
  return (
    <div className="card contact-info-card" style={{ animationDelay: delay }}>
      <div className="card-body contact-info-body">
        <div className="contact-info-icon" aria-hidden="true">{icon}</div>
        <h3 className="contact-info-title">{title}</h3>
        <div className="contact-info-lines">
          {lines.map((l, i) => (
            <p key={i} className={`contact-info-line${l.bold ? ' contact-info-line--bold' : ''}`}>
              {l.text}
            </p>
          ))}
        </div>
        {link && (
          <a href={link} target="_blank" rel="noopener noreferrer" className="contact-info-link">
            {linkLabel}
            <svg viewBox="0 0 24 24" width="13" height="13" stroke="currentColor" fill="none"
              strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
              <path d="M18 13v6a2 2 0 01-2 2H5a2 2 0 01-2-2V8a2 2 0 012-2h6"/>
              <polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/>
            </svg>
          </a>
        )}
      </div>
    </div>
  );
}

export default function Contact() {
  const [form, setForm]       = useState({ name: '', email: '', subject: '', message: '' });
  const [submitted, setSubmit] = useState(false);
  const [errors, setErrors]   = useState({});

  function validate() {
    const e = {};
    if (!form.name.trim())    e.name    = 'Name is required.';
    if (!form.email.trim())   e.email   = 'Email is required.';
    else if (!/\S+@\S+\.\S+/.test(form.email)) e.email = 'Enter a valid email address.';
    if (!form.subject.trim()) e.subject = 'Subject is required.';
    if (!form.message.trim()) e.message = 'Message is required.';
    return e;
  }

  function handleSubmit(e) {
    e.preventDefault();
    const errs = validate();
    if (Object.keys(errs).length) { setErrors(errs); return; }
    setSubmit(true);
  }

  function setField(key, val) {
    setForm(p => ({ ...p, [key]: val }));
    if (errors[key]) setErrors(p => ({ ...p, [key]: '' }));
  }

  return (
    <main className="page-wrapper page-wrapper--wide">
      <div className="contact-stack">

        {/* ── Page Header ── */}
        <div className="card" style={{ animationDelay: '0ms' }}>
          <div className="card-body contact-header">
            <div className="card-icon-wrap" style={{ margin: '0 auto 16px' }} aria-hidden="true">
              <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                <path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/>
              </svg>
            </div>
            <h1 className="card-title">Contact Us</h1>
            <p className="card-subtitle">
              Questions about the project? Reach out to the developer.
            </p>
          </div>
        </div>

        {/* ── Info Cards ── */}
        <div className="contact-info-grid">
          <InfoCard
            delay="60ms"
            icon="🎓"
            title="Developer"
            lines={[
              { text: 'Singh Shubham Kumar Krishnadev', bold: true },
              { text: 'B.E. CSE · 8th Semester' },
              { text: 'Enrollment No: 220220131121' },
            ]}
          />
          <InfoCard
            delay="90ms"
            icon="🏛️"
            title="Institution"
            lines={[
              { text: 'Government Engineering College, Patan', bold: true },
              { text: 'Dept. of Computer Science & Engineering' },
              { text: 'Affiliated to GTU, Ahmedabad' },
            ]}
            link="https://www.gecpatan.ac.in"
            linkLabel="gecpatan.ac.in"
          />
          <InfoCard
            delay="120ms"
            icon="👨‍🏫"
            title="Project Guide"
            lines={[
              { text: 'Prof. Chaudhary Harshad Laljibhai', bold: true },
              { text: 'Internal Guide' },
              { text: 'Dept. of Computer Science & Engineering' },
            ]}
          />
          <InfoCard
            delay="150ms"
            icon="🏢"
            title="Industry Partner"
            lines={[
              { text: 'La Net Team Software Solutions Pvt. Ltd.', bold: true },
              { text: 'Surat, Gujarat' },
              { text: 'Mentor: Mr. Akshay Jain' },
            ]}
            link="https://www.lanetteam.com"
            linkLabel="lanetteam.com"
          />
        </div>

        {/* ── Contact Form + Project Meta ── */}
        <div className="contact-main-grid">

          {/* Form */}
          <div className="card" style={{ animationDelay: '180ms' }}>
            <div className="card-body">
              <h2 className="about-section-title">Send a Message</h2>

              {submitted ? (
                <div className="contact-success" role="alert">
                  <div className="contact-success-icon" aria-hidden="true">✓</div>
                  <p className="contact-success-title">Message Sent!</p>
                  <p className="contact-success-sub">
                    Thanks for reaching out. We'll get back to you shortly.
                  </p>
                  <button className="btn-predict" style={{ marginTop: 16 }}
                    onClick={() => { setSubmit(false); setForm({ name:'', email:'', subject:'', message:'' }); }}>
                    Send Another
                  </button>
                </div>
              ) : (
                <form onSubmit={handleSubmit} noValidate className="contact-form">
                  <div className="field-grid">
                    <div className="field-group">
                      <label className="field-label" htmlFor="c-name">Your Name</label>
                      <div className="input-wrap">
                        <span className="input-icon" aria-hidden="true">
                          <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                            <circle cx="12" cy="8" r="4"/><path d="M4 20c0-4 3.6-7 8-7s8 3 8 7"/>
                          </svg>
                        </span>
                        <input id="c-name" type="text"
                          className={`field-input${errors.name ? ' error' : ''}`}
                          placeholder="e.g. Shubham Singh"
                          value={form.name}
                          onChange={e => setField('name', e.target.value)} />
                      </div>
                      {errors.name && <span className="field-error" role="alert">{errors.name}</span>}
                    </div>

                    <div className="field-group">
                      <label className="field-label" htmlFor="c-email">Email Address</label>
                      <div className="input-wrap">
                        <span className="input-icon" aria-hidden="true">
                          <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                            <rect x="2" y="4" width="20" height="16" rx="2"/>
                            <polyline points="2,4 12,13 22,4"/>
                          </svg>
                        </span>
                        <input id="c-email" type="email"
                          className={`field-input${errors.email ? ' error' : ''}`}
                          placeholder="you@example.com"
                          value={form.email}
                          onChange={e => setField('email', e.target.value)} />
                      </div>
                      {errors.email && <span className="field-error" role="alert">{errors.email}</span>}
                    </div>
                  </div>

                  <div className="field-group">
                    <label className="field-label" htmlFor="c-subject">Subject</label>
                    <div className="input-wrap">
                      <span className="input-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                          <path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/>
                        </svg>
                      </span>
                      <input id="c-subject" type="text"
                        className={`field-input${errors.subject ? ' error' : ''}`}
                        placeholder="Project query, collaboration…"
                        value={form.subject}
                        onChange={e => setField('subject', e.target.value)} />
                    </div>
                    {errors.subject && <span className="field-error" role="alert">{errors.subject}</span>}
                  </div>

                  <div className="field-group">
                    <label className="field-label" htmlFor="c-message">Message</label>
                    <textarea id="c-message"
                      className={`field-textarea${errors.message ? ' error' : ''}`}
                      placeholder="Write your message here…"
                      rows={5}
                      value={form.message}
                      onChange={e => setField('message', e.target.value)} />
                    {errors.message && <span className="field-error" role="alert">{errors.message}</span>}
                  </div>

                  <button type="submit" className="btn-predict">
                    <svg viewBox="0 0 24 24" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"
                      aria-hidden="true">
                      <line x1="22" y1="2" x2="11" y2="13"/>
                      <polygon points="22 2 15 22 11 13 2 9 22 2"/>
                    </svg>
                    Send Message
                  </button>
                </form>
              )}
            </div>
          </div>

          {/* Right sidebar */}
          <div className="contact-sidebar">
            {/* Quick Facts */}
            <div className="card" style={{ animationDelay: '210ms' }}>
              <div className="card-body">
                <h2 className="about-section-title">Quick Facts</h2>
                <div className="quick-facts">
                  {[
                    { label: 'Dataset',    value: 'Bangalore Housing (Kaggle)' },
                    { label: 'Best Model', value: 'Linear Regression' },
                    { label: 'Accuracy',   value: 'R² = 0.8896 (89%)' },
                    { label: 'Backend',    value: 'FastAPI (Python)' },
                    { label: 'Frontend',   value: 'React.js' },
                    { label: 'Duration',   value: '12 Weeks' },
                    { label: 'Year',       value: '2026' },
                  ].map(f => (
                    <div key={f.label} className="quick-fact-row">
                      <span className="quick-fact-label">{f.label}</span>
                      <span className="quick-fact-value">{f.value}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* HOD card */}
            <div className="card" style={{ animationDelay: '240ms' }}>
              <div className="card-body">
                <h2 className="about-section-title">Department Head</h2>
                <div className="hod-card">
                  <div className="hod-avatar" aria-hidden="true">PA</div>
                  <div>
                    <p className="hod-name">Dr. P.A. Barot</p>
                    <p className="hod-role">Head of the Department</p>
                    <p className="hod-dept">Computer Science &amp; Engineering</p>
                    <p className="hod-college">GEC Patan</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

      </div>
    </main>
  );
}