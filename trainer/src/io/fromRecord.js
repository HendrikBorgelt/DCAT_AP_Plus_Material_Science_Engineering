/**
 * Records → graph.
 *
 * Used to load the example solution of a pattern, and records that already exist (picked from
 * the simulated registry or from another exercise, see catalog.js).
 *
 * Embedded objects become nodes with a solid edge. IRIs in reference slots become a dashed edge
 * to the node with that IRI; when the record is in the registry it is loaded as an existing
 * record, otherwise a small stub node stands for it.
 *
 * An existing record is shown read-only ("locked"): its root node carries data.existing, the
 * nodes of its parts carry data.lockedBy (the id of the root node). Its references are not
 * followed: they are listed on the node (data.refs).
 */
import { edgeFor } from '../graph';
import { typeFamily } from '../pattern';

export const X_STEP = 540;
const GAP = 56;
const TYPE_HEIGHT = 80; // the type drop-down at the top of some nodes

function estimateHeight(schema, node, hasType) {
  const { className, shown = [], existing, lockedBy } = node.data;
  if (existing || lockedBy) return 60 + 22 * Math.min(shown.length, 8);
  let h = 52 + 36 + (hasType?.(className) ? TYPE_HEIGHT : 0); // header + "add field" + type
  for (const name of shown) {
    const s = schema.slot(className, name);
    if (!s) continue;
    h += { term: 58, quantity: 96, quality: 60, object: 30, reference: 30 }[s.kind] ?? 40;
  }
  return h;
}

/** Pick the class of an embedded object without record_type: best match among allowed classes. */
function inferClass(schema, item, range, allowed) {
  const pool = allowed.filter(c => schema.isA(c, range));
  const candidates = pool.length ? pool : [range];
  if (candidates.length === 1 || typeof item !== 'object' || !item) return candidates[0];
  const keys = Object.keys(item);
  let best = candidates[0], bestScore = -1;
  for (const c of candidates) {
    const names = new Set(schema.slotsOf(c).map(s => s.name));
    const score = keys.filter(k => names.has(k)).length;
    if (score > bestScore) { best = c; bestScore = score; }
  }
  return best;
}

function toValue(slot, raw) {
  const list = Array.isArray(raw) ? raw : [raw];
  switch (slot.kind) {
    case 'quantity':
    case 'quality':
      return list.filter(x => x && typeof x === 'object').map(x => ({ ...x }));
    case 'term': {
      const items = list.map(x => (typeof x === 'object' ? { ...x } : { id: String(x) }));
      return slot.multivalued ? items : items[0];
    }
    default: {
      const items = list.map(x => (x === null || x === undefined ? '' : String(x)));
      return slot.multivalued ? items : items[0];
    }
  }
}

function objectLabel(item) {
  if (!item || typeof item !== 'object') return String(item ?? '');
  const t = Array.isArray(item.title) ? item.title[0] : item.title;
  return t || item.region_label || item.id || Object.keys(item).slice(0, 3).join(', ');
}

/**
 * Builds nodes and edges from records.
 *   allowed      classes of the exercise (to infer the class of embedded objects)
 *   partSlots    (className) → slots whose parts are loaded as nodes for a locked record
 *                (the others are listed as text); default: all
 */
function makeBuilder(schema, { allowed, partSlots, newId }) {
  const nodes = [];
  const edges = [];
  const children = new Map(); // node id → [child ids] (for the layout)
  const pendingRefs = [];

  function addChild(parent, child) {
    if (!children.has(parent)) children.set(parent, []);
    children.get(parent).push(child);
  }

  function build(record, className, { id, lockRoot = null, existing = null, idMode = 'given' } = {}) {
    const nid = id ?? newId();
    const locked = !!(existing || lockRoot);
    const root = existing ? nid : lockRoot;
    const values = {};
    const shown = [];
    const refs = {};
    const parts = {};
    const loadParts = partSlots?.(className);
    for (const [key, raw] of Object.entries(record ?? {})) {
      const slot = schema.slot(className, key);
      if (!slot || slot.designates_type) continue;
      const list = Array.isArray(raw) ? raw : [raw];
      if (slot.kind === 'object') {
        if (locked && loadParts && !loadParts.includes(key)) {
          parts[key] = list.map(objectLabel);
        } else {
          for (const item of list) {
            if (!item || typeof item !== 'object') continue;
            const childClass = item.record_type && schema.hasClass(item.record_type)
              ? item.record_type
              : inferClass(schema, item, slot.range, allowed);
            const childId = build(item, childClass, { lockRoot: root, idMode });
            edges.push({ ...edgeFor(nid, key, childId, 'object'), ...(locked ? { reconnectable: false, deletable: false } : {}) });
            addChild(nid, childId);
          }
        }
      } else if (slot.kind === 'reference') {
        const iris = list.filter(x => typeof x === 'string' && x);
        if (locked) refs[key] = iris;
        else iris.forEach(iri => pendingRefs.push({ source: nid, slot, iri }));
      } else {
        values[key] = toValue(slot, raw);
      }
      shown.push(key);
    }
    const data = { className, values, shown, idMode: locked ? 'given' : idMode };
    if (Object.keys(refs).length) data.refs = refs;
    if (Object.keys(parts).length) data.parts = parts;
    if (existing) data.existing = existing;
    if (lockRoot) data.lockedBy = lockRoot;
    nodes.push({
      id: nid, type: 'classNode', position: { x: 0, y: 0 }, data,
      ...(lockRoot ? { deletable: false } : {}),
    });
    return nid;
  }

  return { nodes, edges, children, pendingRefs, build, addChild };
}

function existingInfo(entry) {
  return {
    iri: entry.iri,
    origin: entry.origin ?? 'registry',
    ...(entry.exercise ? { exercise: entry.exercise } : {}),
    ...(entry.source ? { source: entry.source } : {}),
  };
}

/** Slots whose parts are shown as nodes for a locked record: the ones the exercise offers. */
function partSlotsFor(pattern) {
  return className => pattern.classes[className]?.slots ?? null;
}

/** The example solution of a pattern as a graph. */
export function recordsToGraph(entries, schema, pattern, catalog = null) {
  let counter = 0;
  const b = makeBuilder(schema, {
    allowed: pattern.classNames,
    partSlots: partSlotsFor(pattern),
    newId: () => `n${++counter}`,
  });
  const roots = entries.map(({ class: className, record }) => b.build(record, className));

  // Resolve references: a node with that IRI, else a registry record, else one stub per IRI
  const byIri = new Map();
  for (const n of b.nodes) {
    const idSlot = schema.identifierOf(n.data.className);
    const iri = idSlot && n.data.values[idSlot];
    if (iri) byIri.set(iri, n.id);
  }
  for (const { source, slot, iri } of b.pendingRefs) {
    let target = byIri.get(iri);
    if (!target) {
      const entry = catalog?.get(iri);
      if (entry) {
        target = b.build(entry.record, entry.class, { existing: existingInfo(entry) });
      } else {
        const className = inferClass(schema, null, slot.range, pattern.classNames);
        const idSlot = schema.identifierOf(className) ?? 'id';
        target = `n${++counter}`;
        b.nodes.push({
          id: target, type: 'classNode', position: { x: 0, y: 0 },
          data: { className, values: { [idSlot]: iri }, shown: [idSlot], stub: true, idMode: 'given' },
        });
      }
      byIri.set(iri, target);
    }
    b.edges.push(edgeFor(source, slot.name, target, 'reference'));
    b.addChild(source, target);
  }

  const hasType = className => !!catalog?.choiceOf(className) || !!typeFamily(pattern, schema, className);
  layoutTree(b.nodes, roots, b.children, schema, hasType);
  return { nodes: b.nodes, edges: b.edges };
}

/**
 * An existing record as nodes, for the node `rootId` at `anchor`: the root's new data, the nodes
 * of its parts and the solid edges to them (positions already placed to the right of the root).
 */
export function existingSubgraph(entry, schema, pattern, rootId, anchor) {
  const b = makeBuilder(schema, {
    allowed: pattern.classNames,
    partSlots: partSlotsFor(pattern),
    newId: () => `${rootId}-p${Math.random().toString(36).slice(2, 8)}`,
  });
  b.build(entry.record, entry.class, { id: rootId, existing: existingInfo(entry) });
  layoutTree(b.nodes, [rootId], b.children, schema);
  const root = b.nodes.find(n => n.id === rootId);
  const dx = anchor.x - root.position.x;
  const dy = anchor.y - root.position.y;
  for (const n of b.nodes) n.position = { x: n.position.x + dx, y: n.position.y + dy };
  return {
    rootData: root.data,
    nodes: b.nodes.filter(n => n.id !== rootId),
    edges: b.edges,
  };
}

/** Left-to-right tree layout: every node is placed once, below its first parent. */
export function layoutTree(nodes, roots, children, schema, hasType) {
  const byId = new Map(nodes.map(n => [n.id, n]));
  const height = id => estimateHeight(schema, byId.get(id), hasType);
  const placed = new Set();
  const span = new Map();

  function measure(id, seen) {
    if (seen.has(id)) return 0;
    seen.add(id);
    const kids = (children.get(id) ?? []).filter(k => !seen.has(k));
    const own = height(id) + GAP;
    const sum = kids.reduce((s, k) => s + measure(k, seen), 0);
    span.set(id, Math.max(own, sum));
    return span.get(id);
  }

  function place(id, depth, y) {
    if (placed.has(id)) return;
    placed.add(id);
    const n = byId.get(id);
    n.position = { x: depth * X_STEP, y: y + Math.round((span.get(id) - height(id) - GAP) / 2) };
    let cy = y;
    for (const k of children.get(id) ?? []) {
      if (placed.has(k)) continue;
      place(k, depth + 1, cy);
      cy += span.get(k) ?? 0;
    }
  }

  const seen = new Set();
  let y = 0;
  for (const r of roots) {
    measure(r, seen);
    place(r, 0, y);
    y += (span.get(r) ?? 0) + GAP * 2;
  }
  // anything not reachable from a root
  for (const n of nodes) {
    if (placed.has(n.id)) continue;
    measure(n.id, seen);
    place(n.id, 0, y);
    y += (span.get(n.id) ?? 0) + GAP * 2;
  }
}
