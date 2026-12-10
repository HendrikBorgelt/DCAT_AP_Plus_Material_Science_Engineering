/** Status bar at the bottom of the canvas: empty required slots, with a jump to the next one. */
import { useState } from 'react';

export function ValidationBar({ violations, onNext }) {
  const [open, setOpen] = useState(false);
  const total = violations.reduce((s, v) => s + v.missing.length, 0);
  if (!total) {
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
              <strong>{v.className}</strong>: {v.missing.join(', ')}
            </div>
          ))}
        </div>
      )}
      <button className="tr-vbar__warn" onClick={() => setOpen(o => !o)} title="Show the empty required slots">
        ⚠ {total} required slot{total > 1 ? 's' : ''} empty
      </button>
      <button className="tr-vbar__next" onClick={() => { onNext(); setOpen(false); }}>→ next</button>
    </div>
  );
}
