/**
 * IRIs of the nodes.
 *
 * In dp_MSE, the software that writes a record gives it its IRI; nobody types IRIs. So a node
 * has one of three id modes (node.data.idMode):
 *
 *   auto      a new record: the IRI is generated, e.g. ex:run/k3f9q2. A part of a record
 *             (a node written inside another one, solid link) gets the IRI of that record plus
 *             the slot, e.g. ex:run/k3f9q2/plan.
 *   existing  a record that already exists (registry or another exercise), picked by its IRI.
 *             Its values are shown read-only; links to it write only its IRI.
 *   given     an IRI that came with the data (the example solutions).
 */

// first match wins (checked with isA, so subclasses get the prefix of their parent)
const PREFIXES = [
  ['Registry', null],
  ['Dataset', 'dataset'],
  ['ModelCalibration', 'calibration'],
  ['Procedure', 'sop'],
  ['DeviceConfiguration', 'config'],
  ['Activity', 'run'],
  ['Machine', 'machine'],
  ['Tool', 'tool'],
  ['Material', 'material'],
  ['Specimen', 'specimen'],
  ['Workpiece', 'workpiece'],
];

const SLOT_SUFFIX = {
  realized_plan: 'plan',
  uses_configuration: 'config',
  was_generated_by: 'activity',
};

export function newAutoKey() {
  return Math.random().toString(36).slice(2, 8).padEnd(6, '0');
}

function prefixOf(schema, className) {
  for (const [cls, prefix] of PREFIXES) {
    if (schema.hasClass(cls) && schema.isA(className, cls)) return prefix;
  }
  return className.replace(/([a-z])([A-Z])/g, '$1-$2').toLowerCase();
}

export const idModeOf = node => node?.data?.idMode ?? 'given';

/** Map node id → IRI ('' when the node has no IRI). */
export function computeIris(nodes, edges, schema) {
  const real = nodes.filter(n => n.type === 'classNode');
  const byId = new Map(real.map(n => [n.id, n]));
  const parentEdge = new Map(); // target → the solid edge it is written in
  const siblings = new Map(); // `${source}|${slot}` → [target ids, in edge order]
  for (const e of edges) {
    if (e.data?.isGhost || e.data?.kind !== 'object') continue;
    if (!parentEdge.has(e.target)) parentEdge.set(e.target, e);
    const k = `${e.source}|${e.sourceHandle}`;
    if (!siblings.has(k)) siblings.set(k, []);
    siblings.get(k).push(e.target);
  }

  const memo = new Map();
  const visiting = new Set();
  function iriOf(id) {
    if (memo.has(id)) return memo.get(id);
    const n = byId.get(id);
    if (!n) return '';
    const idSlot = schema.identifierOf(n.data.className);
    let iri = '';
    if (idSlot) {
      if (idModeOf(n) !== 'auto') {
        iri = String(n.data.values?.[idSlot] ?? '').trim();
      } else {
        const pe = parentEdge.get(id);
        let parentIri = '';
        if (pe && !visiting.has(pe.source)) {
          visiting.add(id);
          parentIri = iriOf(pe.source);
          visiting.delete(id);
        }
        if (parentIri) {
          const list = siblings.get(`${pe.source}|${pe.sourceHandle}`) ?? [id];
          const suffix = SLOT_SUFFIX[pe.sourceHandle] ?? pe.sourceHandle.replace(/_/g, '-');
          iri = `${parentIri}/${suffix}${list.length > 1 ? `-${list.indexOf(id) + 1}` : ''}`;
        } else {
          const prefix = prefixOf(schema, n.data.className) ?? 'record';
          iri = `ex:${prefix}/${n.data.autoKey ?? id.slice(-6)}`;
        }
      }
    }
    memo.set(id, iri);
    return iri;
  }
  const out = new Map();
  for (const n of real) out.set(n.id, iriOf(n.id));
  return out;
}

/** A node shown read-only: an existing record, or a part of one. */
export const isLocked = node => !!(node?.data?.existing || node?.data?.lockedBy);
