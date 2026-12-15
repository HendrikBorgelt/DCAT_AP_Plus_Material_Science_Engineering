/**
 * GhostNode — the open end of a link that is being made (ported from React_flow_test, GC-002).
 *
 * It appears next to the source node when a link row is clicked and lists
 *   - the nodes on the canvas that fit the slot,
 *   - for links by IRI: the records that already exist (your other exercises, the registry),
 *   - the classes of the exercise that fit the slot ("create & connect": a new record).
 * Its handle can also be dragged onto a node. Escape, a click on the canvas or "×" close it.
 */
import { useEffect, useRef, useState } from 'react';
import { Handle, Position } from '@xyflow/react';
import { useTrainer } from '../TrainerContext';

export function GhostNode({ data }) {
  const ctx = useTrainer();
  const [search, setSearch] = useState('');
  const searchRef = useRef(null);

  useEffect(() => { searchRef.current?.focus({ preventScroll: true }); }, []);

  const q = search.trim().toLowerCase();
  const has = (...texts) => !q || texts.some(t => (t ?? '').toLowerCase().includes(q));
  const classes = (ctx.compatibleClasses ?? []).filter(c => has(c));
  const nodes = (ctx.compatibleNodes ?? []).filter(n => has(n.label, n.className));
  const records = (ctx.compatibleRecords ?? []).filter(r => has(r.title, r.iri, r.class));
  const yours = records.filter(r => r.origin === 'yours');
  const registry = records.filter(r => r.origin !== 'yours');
  const reference = data.kind === 'reference';
  const total = (ctx.compatibleClasses?.length ?? 0) + (ctx.compatibleNodes?.length ?? 0) + (ctx.compatibleRecords?.length ?? 0);

  const recordItem = r => (
    <button
      key={`${r.origin}-${r.iri}`}
      className="tr-ghost__item"
      title={`${r.class}\n${r.iri}${r.exercise ? `\nfrom: ${r.exercise}` : ''}`}
      onClick={() => ctx.onConnectRecord(r)}
    >
      <span className={`tr-ghost__dot tr-ghost__dot--${r.origin === 'yours' ? 'yours' : 'registry'}`} />
      <span className="tr-ghost__label">{r.title || r.iri}</span>
      <span className="tr-ghost__class">{r.class}</span>
    </button>
  );

  return (
    <div className={`tr-ghost${reference ? ' tr-ghost--reference' : ''}`}>
      <Handle type="target" position={Position.Left} className="tr-handle tr-handle--in" />
      <Handle type="source" position={Position.Right} id="out" className="tr-handle tr-handle--out" />

      <div className="tr-ghost__header">
        <span className="tr-ghost__slot">{data.slotName}</span>
        <button className="tr-icon-btn nodrag" title="Cancel (Esc)" onClick={e => { e.stopPropagation(); ctx.onDismissGhost(); }}>×</button>
      </div>
      <div className="tr-ghost__hint">
        {reference
          ? 'points to a record by its IRI (dashed link): pick one that exists, or describe a new one'
          : 'is written inside this record (solid link): a new part of it'}
      </div>

      {total > 5 && (
        <input
          ref={searchRef}
          className="tr-input tr-ghost__search nodrag"
          placeholder="Search…"
          value={search}
          onChange={e => setSearch(e.target.value)}
        />
      )}

      <div className="tr-ghost__body nodrag nowheel">
        {nodes.length > 0 && (
          <div className="tr-ghost__section">
            <div className="tr-ghost__section-title">On the canvas</div>
            {nodes.map(n => (
              <button key={n.id} className="tr-ghost__item" title={`${n.className}: ${n.label}`} onClick={() => ctx.onConnectExisting(n.id)}>
                <span className="tr-ghost__dot tr-ghost__dot--existing" />
                <span className="tr-ghost__label">{n.label}</span>
                <span className="tr-ghost__class">{n.className}</span>
              </button>
            ))}
          </div>
        )}
        {yours.length > 0 && (
          <div className="tr-ghost__section">
            <div className="tr-ghost__section-title">From your exercises</div>
            {yours.map(recordItem)}
          </div>
        )}
        {registry.length > 0 && (
          <div className="tr-ghost__section">
            <div className="tr-ghost__section-title">In the registry</div>
            {registry.map(recordItem)}
          </div>
        )}
        <div className="tr-ghost__section">
          <div className="tr-ghost__section-title">{reference ? 'Describe a new record' : 'Create & connect'}</div>
          {classes.length === 0 && <div className="tr-ghost__empty">No class of this exercise fits here.</div>}
          {classes.map(c => (
            <button key={c} className={`tr-ghost__item${classes.some(o => o !== c && ctx.schema.isA(c, o)) ? ' tr-ghost__item--type' : ''}`} title={ctx.schema.cls(c)?.description ?? c} onClick={() => ctx.onCreateAndConnect(c)}>
              <span className="tr-ghost__dot tr-ghost__dot--new" />
              <span className="tr-ghost__label">{c}</span>
            </button>
          ))}
        </div>
      </div>
      <div className="tr-ghost__foot">or drag the dot on the right onto a node</div>
    </div>
  );
}
