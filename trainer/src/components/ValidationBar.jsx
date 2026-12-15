/**
 * Status bar at the bottom of the canvas: empty required slots and implausible values, with a
 * jump to the next node that has some.
 */
import { useState } from 'react';

export function ValidationBar({ violations, onNext }) {
  const [open, setOpen] = useState(false);
  const missing = violations.reduce((s, v) => s + v.missing.length, 0);
  const problems = violations.reduce((s, v) => s + v.problems.length, 0);
  if (!missing && !problems) {
    return (
      <div className="tr-vbar">
        <span className="tr-vbar__ok">✓ All required slots filled</span>
      </div>
    );
  }
  return (
    <div className="tr-vbar">
      {open && (
        <div className="tr-vbar__pop">
          {violations.map(v => (
            <div key={v.nodeId} className="tr-vbar__item">
              <strong>{v.className}</strong>
              {v.missing.length > 0 && <div>empty: {v.missing.join(', ')}</div>}
              {v.problems.map((p, i) => <div key={i}>{p.slot}: {p.text}</div>)}
            </div>
          ))}
        </div>
      )}
      <button className="tr-vbar__warn" onClick={() => setOpen(o => !o)} title="Show what is empty or implausible">
        ⚠ {[
          missing > 0 && `${missing} required slot${missing > 1 ? 's' : ''} empty`,
          problems > 0 && `${problems} implausible value${problems > 1 ? 's' : ''}`,
        ].filter(Boolean).join(' · ')}
      </button>
      <button className="tr-vbar__next" onClick={() => { onNext(); setOpen(false); }}>→ next</button>
    </div>
  );
}
