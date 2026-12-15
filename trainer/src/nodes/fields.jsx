/**
 * Field controls of a class node, one per slot kind (see schema/model.js).
 * All inputs carry `nodrag` so typing and selecting text does not move the node, and `nowheel`
 * where scrolling inside the control must not zoom the canvas.
 *
 * Nobody types IRIs: the id of a node is generated or picked from records that already exist
 * (IdField), terms come from a list or are defined once (TermPicker), units and quantity kinds
 * come from lists that only offer what fits the slot (UnitSelect, KindSelect). The lists come
 * from the simulated registry and vocabulary (catalog.js).
 */
import { useEffect, useRef, useState } from 'react';
import { DEFAULT_ROLE, ROLES } from '../problems';

const PLACEHOLDER = {
  datetime: '2026-11-03T09:12:00+01:00',
  date: '2026-11-03',
  uriorcurie: 'ex:…',
  uri: 'https://…',
  curie: 'prefix:term',
};

export const KIND_ICON = {
  value: 'Aa', enum: '▾', term: '◇', curie: '@',
  quantity: '#', quality: '“', object: '→', reference: '⇢',
};

export const KIND_LABEL = {
  value: 'value', enum: 'choice from a list', term: 'term from a vocabulary (IRI + label)', curie: 'CURIE',
  quantity: 'number with unit', quality: 'text value', object: 'link, written here',
  reference: 'link to a record, by IRI',
};

/** Closes a pop-up on a click outside `ref` and on Escape (without closing anything else). */
function usePopover(open, setOpen, ref, focusRef) {
  useEffect(() => {
    if (!open) return undefined;
    const close = e => { if (!ref.current?.contains(e.target)) setOpen(false); };
    const esc = e => { if (e.key === 'Escape') { e.stopPropagation(); setOpen(false); } };
    document.addEventListener('pointerdown', close, true);
    document.addEventListener('keydown', esc, true);
    focusRef?.current?.focus({ preventScroll: true });
    return () => {
      document.removeEventListener('pointerdown', close, true);
      document.removeEventListener('keydown', esc, true);
    };
  }, [open, setOpen, ref, focusRef]);
}

const matches = (q, ...texts) => !q || texts.some(t => (t ?? '').toLowerCase().includes(q));

// ── Type of a node ─────────────────────────────────────────────────────────────

/**
 * The type of a node, at its top: the fields below follow it. Either a subclass (a procedure
 * that becomes a WAAM procedure) or a choice of the class (the kind of a segment).
 *   extras: fields that only this type has and that are not shown yet, added with a click
 */
export function TypeChooser({ label, value, options, placeholder, note, extras = [], onChange }) {
  return (
    <div className="tr-type">
      <div className="tr-type__label">{label}</div>
      <select
        className={`tr-input tr-select tr-type__select nodrag${value ? '' : ' tr-type__select--empty'}`}
        value={value ?? ''}
        onChange={e => onChange(e.target.value)}
      >
        {placeholder && <option value="">{placeholder}</option>}
        {options.map(o => <option key={o.value} value={o.value} title={o.title ?? ''}>{o.label ?? o.value}</option>)}
      </select>
      <div className="tr-type__note">{note}</div>
      {extras.length > 0 && (
        <div className="tr-type__extras">
          {extras.map(x => (
            <button key={x.name} className="tr-type__extra nodrag" title={x.title} onClick={x.onAdd}>+ {x.name}</button>
          ))}
        </div>
      )}
    </div>
  );
}

// ── IRI of a node ───────────────────────────────────────────────────────────────

const ORIGIN_LABEL = { auto: 'auto', registry: 'registry', yours: 'yours', given: 'given' };

/**
 * The IRI of a node: generated ("auto"), or an existing record picked from the registry or from
 * another exercise. Parts of a record (solid link to them) always get the IRI of the record.
 */
export function IdField({ iri, mode, origin, embedded, candidates, onPick, onAuto }) {
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState('');
  const ref = useRef(null);
  const searchRef = useRef(null);
  usePopover(open, setOpen, ref, searchRef);

  const q = query.trim().toLowerCase();
  const fit = (candidates ?? []).filter(r => matches(q, r.title, r.iri, r.class));
  const groups = [
    ['From your exercises', fit.filter(r => r.origin === 'yours')],
    ['Registry (simulated)', fit.filter(r => r.origin !== 'yours')],
  ].filter(([, list]) => list.length);
  const badge = mode === 'existing' ? (origin ?? 'registry') : mode;

  return (
    <div className="tr-idfield" ref={ref}>
      <button
        className={`tr-idfield__btn nodrag tr-idfield__btn--${badge}`}
        onClick={() => { setOpen(o => !o); setQuery(''); }}
        title={'The IRI of this record.\nauto: a new record, the IRI is generated.\nregistry / yours: a record that already exists, picked by its IRI.'}
      >
        <span className={`tr-idfield__badge tr-idfield__badge--${badge}`}>{ORIGIN_LABEL[badge] ?? badge}</span>
        <span className="tr-idfield__iri">{iri || '—'}</span>
        <span className="tr-idfield__caret">▾</span>
      </button>
      {open && (
        <div className="tr-pop nodrag nowheel">
          <button className={`tr-pop__item${mode === 'auto' ? ' tr-pop__item--on' : ''}`} onClick={() => { onAuto(); setOpen(false); }}>
            <span className="tr-pop__main">
              <span className="tr-pop__title">Auto: a new record</span>
              <span className="tr-pop__sub">The IRI is generated, as your software would do.</span>
            </span>
            {mode === 'auto' && <span className="tr-pop__check">✓</span>}
          </button>
          {embedded ? (
            <div className="tr-pop__note">This node is a part of the record that links to it (solid link): its IRI is made from that record’s IRI.</div>
          ) : (
            <>
              <input
                ref={searchRef}
                className="tr-input tr-pop__search"
                placeholder={`Search ${candidates?.length ?? 0} existing records…`}
                value={query}
                onChange={e => setQuery(e.target.value)}
              />
              <div className="tr-pop__list">
                {groups.length === 0 && <div className="tr-pop__empty">No existing record of this class{q ? ' matches' : ''}.</div>}
                {groups.map(([label, list]) => (
                  <div key={label}>
                    <div className="tr-pop__group">{label}</div>
                    {list.map(r => (
                      <button
                        key={`${r.origin}-${r.iri}`}
                        className={`tr-pop__item${r.iri === iri && mode === 'existing' ? ' tr-pop__item--on' : ''}`}
                        title={`${r.class}\n${r.iri}${r.exercise ? `\nfrom: ${r.exercise}` : ''}`}
                        onClick={() => { onPick(r); setOpen(false); }}
                      >
                        <span className="tr-pop__main">
                          <span className="tr-pop__title">{r.title || r.iri}</span>
                          <span className="tr-pop__sub">{r.iri}{r.origin === 'yours' ? ` · ${r.exercise}` : ''}</span>
                        </span>
                        <span className="tr-pop__class">{r.class}</span>
                      </button>
                    ))}
                  </div>
                ))}
              </div>
            </>
          )}
        </div>
      )}
    </div>
  );
}

// ── Terms (type, investigated_property, ...) ───────────────────────────────────

/** A term from the vocabulary, or a new one with its own IRI and label. */
function TermPicker({ options, value, onChange, invalid }) {
  const v = value && typeof value === 'object' ? value : {};
  const known = options.find(o => o.id === v.id);
  const [custom, setCustom] = useState(!!v.id && !known);
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState('');
  const ref = useRef(null);
  const searchRef = useRef(null);
  usePopover(open, setOpen, ref, searchRef);

  if (custom) {
    return (
      <div className="tr-term tr-term--custom">
        <input
          className={`tr-input nodrag tr-term__id${invalid || (v.title && !v.id) ? ' tr-input--invalid' : ''}`}
          placeholder="IRI, e.g. ex:vocab/…"
          value={v.id ?? ''}
          onChange={e => onChange({ ...v, id: e.target.value })}
        />
        <input
          className={`tr-input nodrag tr-term__title${v.id && !v.title ? ' tr-input--invalid' : ''}`}
          placeholder="label"
          value={v.title ?? ''}
          onChange={e => onChange({ ...v, title: e.target.value })}
        />
        <button className="tr-icon-btn nodrag" title="Back to the list" onClick={() => { setCustom(false); onChange({}); }}>↩</button>
      </div>
    );
  }

  const q = query.trim().toLowerCase();
  const fit = options.filter(o => matches(q, o.title, o.id));
  return (
    <div className="tr-termpick" ref={ref}>
      <button
        className={`tr-termpick__btn nodrag${invalid ? ' tr-input--invalid' : ''}${known ? '' : ' tr-termpick__btn--empty'}`}
        onClick={() => { setOpen(o => !o); setQuery(''); }}
        title={known ? `${known.title}\n${known.id}` : 'Choose a term'}
      >
        <span className="tr-termpick__label">{known ? (known.title || known.id) : 'choose…'}</span>
        {known && <span className="tr-termpick__iri">{known.id}</span>}
        <span className="tr-idfield__caret">▾</span>
      </button>
      {open && (
        <div className="tr-pop nodrag nowheel">
          {options.length > 6 && (
            <input ref={searchRef} className="tr-input tr-pop__search" placeholder="Search terms…" value={query} onChange={e => setQuery(e.target.value)} />
          )}
          <div className="tr-pop__list">
            {fit.length === 0 && <div className="tr-pop__empty">No term {q ? 'matches' : 'in the vocabulary yet'}.</div>}
            {fit.map(o => (
              <button
                key={o.id}
                className={`tr-pop__item${o.id === v.id ? ' tr-pop__item--on' : ''}`}
                onClick={() => { onChange({ id: o.id, title: o.title }); setOpen(false); }}
              >
                <span className="tr-pop__main">
                  <span className="tr-pop__title">{o.title || o.id}</span>
                  <span className="tr-pop__sub">{o.id}</span>
                </span>
              </button>
            ))}
          </div>
          <button className="tr-pop__new" onClick={() => { setCustom(true); setOpen(false); onChange({}); }}>
            ＋ New term: give its IRI and label
          </button>
        </div>
      )}
    </div>
  );
}

// ── Quantities: value, unit, quantity kind ─────────────────────────────────────

function unitText(catalog, u) {
  const sym = catalog.unitSymbol(u.id);
  return `${sym ? `${sym} · ` : ''}${u.label || u.id.replace(/^unit:/, '')}`;
}

const hasNumber = row => row.value !== '' && row.value !== undefined && row.value !== null;

/** The units that fit: those of the slot (rule.units), else those of the chosen quantity kind. */
function UnitSelect({ catalog, rule, kind, value, onChange, invalid }) {
  const byKind = catalog.unitsForKind(kind);
  const fit = rule.units ?? byKind.fit;
  const options = rule.units || fit.length ? fit : byKind.other;
  const misfit = !!value && !options.some(u => u.id === value);
  return (
    <select
      className={`tr-input tr-select tr-qty__unit nodrag${invalid || misfit ? ' tr-input--invalid' : ''}`}
      value={value ?? ''}
      onChange={e => onChange(e.target.value)}
      title={value || 'unit'}
    >
      <option value="">unit…</option>
      {misfit && <option value={value}>{catalog.unitSymbol(value) || value} (does not fit)</option>}
      {options.map(u => <option key={u.id} value={u.id}>{unitText(catalog, u)}</option>)}
    </select>
  );
}

/** The quantity kind: set by the slot (shown as text), else picked from a list. */
function KindSelect({ catalog, rule, value, onChange }) {
  if (rule.kinds?.length === 1 && (!value || value === rule.kinds[0])) {
    return (
      <span className="tr-qty__kind" title={`quantity kind: ${rule.kinds[0]}\nset by the field`}>
        {catalog.kindLabel(rule.kinds[0])}
      </span>
    );
  }
  const pool = rule.kinds ? catalog.kinds.filter(k => rule.kinds.includes(k.id)) : catalog.kinds;
  const misfit = !!value && !pool.some(k => k.id === value);
  const kinds = [...pool].sort((a, b) => a.label.localeCompare(b.label));
  return (
    <select
      className={`tr-input tr-input--soft tr-select nodrag${misfit && rule.kinds ? ' tr-input--invalid' : ''}`}
      value={value ?? ''}
      onChange={e => onChange(e.target.value)}
      title={value ? `quantity kind: ${value}` : 'quantity kind'}
    >
      <option value="">quantity kind…</option>
      {misfit && <option value={value}>{catalog.kindLabel(value)}{rule.kinds ? ' (does not fit)' : ''}</option>}
      {kinds.map(k => <option key={k.id} value={k.id}>{k.label}</option>)}
    </select>
  );
}

const ROLE_TITLE = 'The role of the value. A second value of the same quantity needs another role, '
  + 'e.g. the measured value next to the specified one.';

function RoleSelect({ value, taken, onChange }) {
  return (
    <select className="tr-input tr-input--soft tr-select nodrag" value={value || DEFAULT_ROLE} onChange={e => onChange(e.target.value)} title={ROLE_TITLE}>
      {ROLES.map(r => <option key={r} value={r} disabled={taken.includes(r)}>{r}</option>)}
    </select>
  );
}

function QuantityInputs({ row, onChange, catalog, rule, invalid, rolesTaken }) {
  const set = patch => onChange({ ...row, has_quantity_type: row.has_quantity_type || rule.kind, ...patch });
  // another quantity kind: a unit that does not belong to it goes
  const setKind = kind => {
    const { fit } = catalog.unitsForKind(kind);
    const keep = !row.unit || !fit.length || fit.some(u => u.id === row.unit);
    set({ has_quantity_type: kind, ...(keep ? {} : { unit: '' }) });
  };
  return (
    <div className="tr-qty">
      <div className="tr-qty__line">
        <input className={`tr-input tr-qty__value nodrag${invalid ? ' tr-input--invalid' : ''}`} type="number" step="any" placeholder="value" value={row.value ?? ''} onChange={e => set({ value: e.target.value })} />
        <UnitSelect catalog={catalog} rule={rule} kind={row.has_quantity_type} value={row.unit} onChange={unit => set({ unit })} invalid={hasNumber(row) && !row.unit} />
      </div>
      <div className="tr-qty__line">
        <KindSelect catalog={catalog} rule={rule} value={row.has_quantity_type} onChange={setKind} />
        {rolesTaken && <RoleSelect value={row.value_role} taken={rolesTaken} onChange={r => set({ value_role: r })} />}
        <input className="tr-input tr-input--soft nodrag" placeholder="label (optional)" value={row.title ?? ''} onChange={e => set({ title: e.target.value })} />
      </div>
    </div>
  );
}

/** The rows of a list of values, each with "×" when there are several. */
function ValueRows({ rows, onChange, render, children }) {
  return (
    <div className="tr-rows">
      {rows.map((r, i) => (
        <div className="tr-rows__row" key={i}>
          {render(r, nr => onChange(rows.map((x, j) => (j === i ? nr : x))), i)}
          {rows.length > 1 && (
            <button className="tr-icon-btn nodrag" title="Remove this value" onClick={() => onChange(rows.filter((_, j) => j !== i))}>×</button>
          )}
        </div>
      ))}
      {children}
    </div>
  );
}

/**
 * The values of a quantity slot. Unit and quantity kind follow the typical unit that the schema
 * states for the slot. A slot holds one value; a second one needs another role (specified,
 * measured, ...), otherwise the two contradict each other.
 */
function QuantityRows({ slot, value, onChange, invalid, catalog }) {
  const rule = catalog.quantityRule(slot);
  const empty = { value: '', unit: rule.unit, has_quantity_type: rule.kind };
  const rows = Array.isArray(value) && value.length ? value : [empty];
  const roles = rows.map(r => r.value_role || DEFAULT_ROLE);
  const freeRole = ['measured', ...ROLES].find(r => !roles.includes(r));
  const addInRole = () => onChange([
    ...rows.map((r, i) => ({ ...r, value_role: roles[i] })),
    { ...empty, unit: rows[rows.length - 1].unit || empty.unit, value_role: freeRole },
  ]);
  return (
    <ValueRows
      rows={rows}
      onChange={onChange}
      render={(r, set, i) => (
        <QuantityInputs
          row={r}
          catalog={catalog}
          rule={rule}
          invalid={invalid}
          rolesTaken={!rule.several && rows.length > 1 ? roles.filter((_, j) => j !== i) : null}
          onChange={set}
        />
      )}
    >
      {slot.multivalued && rule.several && (
        <button className="tr-mini-add nodrag" onClick={() => onChange([...rows, empty])}>+ value</button>
      )}
      {slot.multivalued && !rule.several && freeRole && rows.every(hasNumber) && (
        <button className="tr-mini-add nodrag" title={ROLE_TITLE} onClick={addInRole}>+ value in another role</button>
      )}
    </ValueRows>
  );
}

/** Text values with an optional label (a furnace atmosphere). */
function QualityRows({ slot, value, onChange, invalid }) {
  const rows = Array.isArray(value) && value.length ? value : [{ value: '' }];
  return (
    <ValueRows
      rows={rows}
      onChange={onChange}
      render={(row, set) => (
        <div className="tr-qty">
          <div className="tr-qty__line">
            <input className={`tr-input nodrag${invalid ? ' tr-input--invalid' : ''}`} placeholder="value" value={row.value ?? ''} onChange={e => set({ ...row, value: e.target.value })} />
          </div>
          <div className="tr-qty__line">
            <input className="tr-input tr-input--soft nodrag" placeholder="label (optional)" value={row.title ?? ''} onChange={e => set({ ...row, title: e.target.value })} />
          </div>
        </div>
      )}
    >
      {slot.multivalued && <button className="tr-mini-add nodrag" onClick={() => onChange([...rows, { value: '' }])}>+ value</button>}
    </ValueRows>
  );
}

// ── Plain values ────────────────────────────────────────────────────────────────

function ScalarInput({ slot, value, onChange, invalid, enumValues }) {
  const cls = `tr-input nodrag${invalid ? ' tr-input--invalid' : ''}`;
  if (slot.kind === 'enum') {
    return (
      <select className={`${cls} tr-select`} value={value ?? ''} onChange={e => onChange(e.target.value)}>
        <option value="">—</option>
        {enumValues.map(v => (
          <option key={v.text} value={v.text} title={v.description ?? ''}>{v.text}</option>
        ))}
      </select>
    );
  }
  if (slot.type === 'boolean') {
    return (
      <select className={`${cls} tr-select`} value={value ?? ''} onChange={e => onChange(e.target.value)}>
        <option value="">—</option>
        <option value="true">true</option>
        <option value="false">false</option>
      </select>
    );
  }
  const placeholder = slot.kind === 'curie' ? PLACEHOLDER.curie : (PLACEHOLDER[slot.type] ?? slot.range);
  return (
    <input
      className={cls}
      type={slot.type === 'number' ? 'number' : 'text'}
      step="any"
      value={value ?? ''}
      placeholder={placeholder}
      onChange={e => onChange(e.target.value)}
    />
  );
}

/** One or more entries with "+" (multivalued) and "×" per entry. */
function Entries({ slot, value, onChange, empty, render, addLabel = '+' }) {
  const list = Array.isArray(value) ? value : (value === undefined || value === null || value === '' ? [] : [value]);
  const shownList = list.length ? list : [empty];
  const set = (i, v) => {
    const next = shownList.map((x, j) => (j === i ? v : x));
    onChange(slot.multivalued ? next : next[0]);
  };
  const remove = i => {
    const next = shownList.filter((_, j) => j !== i);
    onChange(slot.multivalued ? next : (next[0] ?? undefined));
  };
  return (
    <div className="tr-entries">
      {shownList.map((v, i) => (
        <div className="tr-entries__row" key={i}>
          <div className="tr-entries__body">{render(v, nv => set(i, nv), i)}</div>
          {slot.multivalued && shownList.length > 1 && (
            <button className="tr-icon-btn nodrag" title="Remove this entry" onClick={() => remove(i)}>×</button>
          )}
        </div>
      ))}
      {slot.multivalued && (
        <button className="tr-mini-add nodrag" onClick={() => onChange([...shownList, empty])}>{addLabel}</button>
      )}
    </div>
  );
}

export function FieldControl({ schema, catalog, className, slot, value, onChange, invalid }) {
  switch (slot.kind) {
    case 'quantity':
      return <QuantityRows slot={slot} value={value} onChange={onChange} invalid={invalid} catalog={catalog} />;
    case 'quality':
      return <QualityRows slot={slot} value={value} onChange={onChange} invalid={invalid} />;
    case 'term': {
      const options = catalog.terms(slot.name, className);
      return (
        <Entries slot={slot} value={value} onChange={onChange} empty={{}} addLabel="+ term"
          render={(v, set, i) => <TermPicker key={i} options={options} value={v} onChange={set} invalid={invalid} />} />
      );
    }
    default: {
      const enumValues = slot.kind === 'enum' ? schema.enumValues(slot.range) : [];
      return (
        <Entries slot={slot} value={value} onChange={onChange} empty=""
          render={(v, set) => <ScalarInput slot={slot} value={v} onChange={set} invalid={invalid} enumValues={enumValues} />} />
      );
    }
  }
}

// ── Read-only values (records that already exist) ──────────────────────────────

function readValue(catalog, slot, v) {
  if (v === null || v === undefined || v === '') return '';
  if (Array.isArray(v)) return v.map(x => readValue(catalog, slot, x)).filter(Boolean).join(', ');
  if (typeof v !== 'object') return String(v);
  if (slot.kind === 'quantity' || 'unit' in v) {
    const sym = v.unit ? catalog.unitSymbol(v.unit) : '';
    const num = v.value ?? '';
    const label = v.title ? `${v.title}: ` : '';
    return `${label}${num}${sym ? ` ${sym}` : ''}`;
  }
  if (slot.kind === 'quality') return v.title ? `${v.title}: ${v.value ?? ''}` : String(v.value ?? '');
  return v.title || v.id || Object.values(v).filter(x => typeof x !== 'object').join(' ');
}

const tail = iri => String(iri).split(/[/#:]/).filter(Boolean).pop() ?? iri;

/** The values of an existing record, as short lines of text. */
export function ReadOnlyFields({ schema, catalog, className, values, refs, parts, skip, max = 7 }) {
  const [all, setAll] = useState(false);
  const rows = [];
  for (const slot of schema.slotsOf(className)) {
    if (skip.has(slot.name)) continue;
    if (refs?.[slot.name]) {
      rows.push({ slot, text: refs[slot.name].map(tail).join(', '), title: refs[slot.name].join('\n'), ref: true });
      continue;
    }
    if (parts?.[slot.name]) {
      rows.push({ slot, text: parts[slot.name].join(', ') });
      continue;
    }
    const text = readValue(catalog, slot, values?.[slot.name]);
    if (text) rows.push({ slot, text });
  }
  const shown = all ? rows : rows.slice(0, max);
  return (
    <div className="tr-ro">
      {shown.map(({ slot, text, title, ref }) => (
        <div key={slot.name} className="tr-ro__row" title={title ?? `${slot.name}: ${text}`}>
          <span className="tr-ro__name">{slot.name}</span>
          <span className={`tr-ro__value${ref ? ' tr-ro__value--ref' : ''}`}>{ref ? '⇢ ' : ''}{text}</span>
        </div>
      ))}
      {rows.length > max && (
        <button className="tr-mini-add nodrag" onClick={() => setAll(a => !a)}>
          {all ? 'show less' : `show all ${rows.length} fields`}
        </button>
      )}
    </div>
  );
}

// ── "+ add field" ───────────────────────────────────────────────────────────────

/** "+ add field" button with a searchable drop-down of the slots not shown yet. */
export function AddFieldMenu({ options, onPick }) {
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState('');
  const ref = useRef(null);
  const inputRef = useRef(null);
  usePopover(open, setOpen, ref, inputRef);

  if (!options.length) return null;

  const q = query.trim().toLowerCase();
  const match = s => matches(q, s.name, s.description);
  const groups = [
    ['Recommended', options.filter(s => s.recommended && match(s))],
    ['Links to other records', options.filter(s => !s.recommended && (s.kind === 'object' || s.kind === 'reference') && match(s))],
    ['Fields', options.filter(s => !s.recommended && s.kind !== 'object' && s.kind !== 'reference' && match(s))],
  ].filter(([, list]) => list.length);

  return (
    <div className="tr-addfield" ref={ref}>
      <button
        className={`tr-addfield__btn nodrag${open ? ' tr-addfield__btn--open' : ''}`}
        onClick={() => { setOpen(o => !o); setQuery(''); }}
        title="Show another slot of this class"
      >
        + add field <span className="tr-addfield__count">{options.length}</span>
      </button>
      {open && (
        <div className="tr-addfield__menu nodrag nowheel">
          {options.length > 6 && (
            <input
              ref={inputRef}
              className="tr-input tr-addfield__search"
              placeholder="Search slots…"
              value={query}
              onChange={e => setQuery(e.target.value)}
            />
          )}
          <div className="tr-addfield__list">
            {groups.length === 0 && <div className="tr-addfield__empty">No match</div>}
            {groups.map(([label, list]) => (
              <div key={label} className="tr-addfield__group">
                <div className="tr-addfield__group-title">{label}</div>
                {list.map(s => (
                  <button
                    key={s.name}
                    className="tr-addfield__item"
                    title={`${s.description || s.name}\n\n${KIND_LABEL[s.kind] ?? s.kind}: ${s.range}${s.multivalued ? ' (list)' : ''}`}
                    onClick={() => { onPick(s.name); setOpen(false); }}
                  >
                    <span className={`tr-kind tr-kind--${s.kind}`}>{KIND_ICON[s.kind] ?? '·'}</span>
                    <span className="tr-addfield__name">{s.name}</span>
                    <span className="tr-addfield__range">{s.range}</span>
                  </button>
                ))}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
