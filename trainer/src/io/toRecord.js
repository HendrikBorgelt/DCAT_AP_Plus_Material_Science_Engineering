/**
 * Graph → records.
 *
 * Every node that is not written inside another node (no incoming solid edge) becomes a record
 * of its own. Solid edges (kind "object") embed the target in the source; dashed edges (kind
 * "reference") write the IRI of the target, as dp_MSE does for registry records.
 *
 * Records that already exist (picked from the registry or from another exercise, see iri.js)
 * are not written again: links to them write their IRI. The same holds for a node that only
 * has an IRI and is only referenced (a record that lives elsewhere).
 *
 * IRIs come from computeIris() (iri.js): generated, picked or given.
 */
import { dump } from 'js-yaml';
import { isLinkSlot } from '../schema/model';
import { computeIris, isLocked } from '../iri';

export const isEmpty = v =>
  v === undefined || v === null || v === '' ||
  (Array.isArray(v) && v.every(isEmpty)) ||
  (typeof v === 'object' && !Array.isArray(v) && Object.values(v).every(isEmpty));

const NUMBERS = ['value', 'lower_bound', 'upper_bound'];

/** True if a slot of a node says something; a quantity needs a number, a unit is not enough. */
export function slotHasValue(slot, v) {
  if (slot?.kind !== 'quantity') return !isEmpty(v);
  return (Array.isArray(v) ? v : [v]).some(r => NUMBERS.some(k => !isEmpty(r?.[k])));
}

function convertScalar(slot, v) {
  if (typeof v !== 'string') return v;
  const t = v.trim();
  if (slot?.type === 'number') {
    const n = Number(t);
    return t !== '' && !Number.isNaN(n) ? n : t;
  }
  if (slot?.type === 'boolean') return t === 'true' ? true : t === 'false' ? false : t;
  return t;
}

function cleanObject(obj, schema, className) {
  const out = {};
  for (const [k, v] of Object.entries(obj ?? {})) {
    if (isEmpty(v)) continue;
    out[k] = convertScalar(className ? schema.slot(className, k) : null, v);
  }
  return out;
}

function serializeValue(schema, slot, value) {
  const list = Array.isArray(value) ? value : [value];
  let items;
  switch (slot.kind) {
    case 'term':
      items = list.map(v => cleanObject(v, schema, slot.range)).filter(o => Object.keys(o).length);
      break;
    case 'quantity':
      items = list.filter(v => slotHasValue(slot, v)).map(v => cleanObject(v, schema, slot.range));
      break;
    case 'quality':
      items = list.map(v => cleanObject(v, schema, slot.range)).filter(o => Object.keys(o).length);
      break;
    default:
      items = list.filter(v => !isEmpty(v)).map(v => convertScalar(slot, v));
  }
  if (!items.length) return undefined;
  return slot.multivalued ? items : items[0];
}

function graphIndex(nodes, edges) {
  const real = nodes.filter(n => n.type === 'classNode');
  const byId = new Map(real.map(n => [n.id, n]));
  const out = new Map();
  const parentOf = new Map(); // target → source of the solid edge it is written in
  for (const e of edges) {
    if (e.data?.isGhost || !byId.has(e.source) || !byId.has(e.target)) continue;
    if (!out.has(e.source)) out.set(e.source, []);
    out.get(e.source).push(e);
    if (e.data?.kind === 'object' && !parentOf.has(e.target)) parentOf.set(e.target, e.source);
  }
  const referenced = new Set(edges.filter(e => e.data?.kind === 'reference').map(e => e.target));
  return { real, byId, out, parentOf, referenced };
}

function makeSerializer(schema, index, iris) {
  const { byId, out } = index;
  return function serialize(node, parentRange, path = new Set([node.id])) {
    const { className, values = {} } = node.data;
    const obj = {};
    const idSlot = schema.identifierOf(className);
    const iri = iris.get(node.id);
    if (idSlot && iri) obj[idSlot] = iri;
    const designator = schema.slotsOf(className).find(s => s.designates_type);
    if (parentRange && parentRange !== className && designator) obj[designator.name] = className;

    for (const slot of schema.slotsOf(className)) {
      if (slot.name === idSlot || slot.designates_type) continue;
      if (isLinkSlot(slot)) {
        const links = (out.get(node.id) ?? []).filter(e => e.sourceHandle === slot.name);
        const items = [];
        for (const e of links) {
          const target = byId.get(e.target);
          if (slot.kind === 'object' && !target.data.existing) {
            if (path.has(target.id)) continue; // cycle guard
            items.push(serialize(target, slot.range, new Set([...path, target.id])));
          } else {
            items.push(iris.get(target.id) || `<IRI of ${target.data.className} missing>`);
          }
        }
        // an existing record keeps the references it has in the registry
        if (!items.length && node.data.refs?.[slot.name]) items.push(...node.data.refs[slot.name]);
        if (items.length) obj[slot.name] = slot.multivalued ? items : items[0];
        continue;
      }
      const v = values[slot.name];
      if (isEmpty(v)) continue;
      const ser = serializeValue(schema, slot, v);
      if (ser !== undefined) obj[slot.name] = ser;
    }
    return obj;
  };
}

export function graphToRecords(nodes, edges, schema, iris = computeIris(nodes, edges, schema)) {
  const index = graphIndex(nodes, edges);
  const serialize = makeSerializer(schema, index, iris);
  const records = [];
  for (const node of index.real) {
    if (index.parentOf.has(node.id) || isLocked(node)) continue;
    const { className, values = {} } = node.data;
    const idSlot = schema.identifierOf(className);
    const onlyId = Object.entries(values).every(([k, v]) => k === idSlot || isEmpty(v))
      && !(index.out.get(node.id) ?? []).length;
    if (index.referenced.has(node.id) && onlyId) continue; // a record that lives elsewhere
    records.push({ className, record: serialize(node, null) });
  }
  return records;
}

/**
 * The records a graph adds, so that other exercises can pick them: every new node with an IRI
 * that is a record of its own, or one of the records in a list of a record without IRI
 * (a Registry).
 */
export function ownRecords(nodes, edges, schema, iris = computeIris(nodes, edges, schema)) {
  const index = graphIndex(nodes, edges);
  const serialize = makeSerializer(schema, index, iris);
  const result = [];
  for (const node of index.real) {
    const iri = iris.get(node.id);
    if (!iri || isLocked(node) || node.data.stub) continue;
    const parent = index.byId.get(index.parentOf.get(node.id));
    if (parent && iris.get(parent.id)) continue; // a part of another record
    const record = serialize(node, null);
    if (Object.keys(record).length < 2) continue; // only an IRI: nothing to reuse
    const title = Array.isArray(record.title) ? record.title[0] : record.title;
    result.push({ iri, class: node.data.className, title: title ?? '', record });
  }
  return result;
}

export function recordsToYaml(records) {
  if (!records.length) return '# The canvas is empty.\n';
  return records.map(({ className, record }) =>
    `# validate-as: ${className}\n` +
    dump(record, { lineWidth: 100, noRefs: true, flowLevel: -1 })
  ).join('---\n');
}

export function recordsToJson(records) {
  const data = records.map(({ className, record }) => ({ '@type': className, ...record }));
  return JSON.stringify(data.length === 1 ? data[0] : data, null, 2) + '\n';
}
