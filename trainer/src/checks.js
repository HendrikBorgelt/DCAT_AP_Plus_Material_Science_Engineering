/**
 * Live checklist of an exercise.
 *
 *   { node: Class, filled: [slot, ...] }   a new node of Class (or a subclass) whose slots are
 *                                          filled
 *     values: {slot: value}                ... and whose plain slots have these values
 *                                          (e.g. segment_kind: heating)
 *   { edge: [Source, slot, Target] }       a link from a new Source node to a Target node
 *     existing: true                       ... and the Target is a record that already exists
 *                                          (picked from the registry or another exercise)
 *
 * "New" means: described in this exercise. Records that were picked by their IRI are read-only
 * and only count as link targets.
 */
import { slotHasValue } from './io/toRecord';
import { isLinkSlot } from './schema/model';
import { isLocked } from './iri';
import { nodeProblems } from './problems';

function slotFilled(schema, node, slotName, edges, iris) {
  const slot = schema.slot(node.data.className, slotName);
  if (isLinkSlot(slot)) return edges.some(e => e.source === node.id && e.sourceHandle === slotName);
  if (slotName === schema.identifierOf(node.data.className)) return !!iris?.get(node.id);
  return slotHasValue(slot, node.data.values?.[slotName]);
}

export function checkLabel(chk) {
  if (chk.label) return chk.label;
  if (chk.edge) {
    const [s, slot, t] = chk.edge;
    return `${s} → ${slot} → ${t}`;
  }
  const filled = chk.filled?.length ? ` with ${chk.filled.join(', ')}` : '';
  return `A ${chk.node}${filled}`;
}

export function evaluateChecks(checks, nodes, edges, schema, iris) {
  const real = nodes.filter(n => n.type === 'classNode');
  const byId = new Map(real.map(n => [n.id, n]));
  return checks.map(chk => {
    let done = false;
    if (chk.edge) {
      const [s, slot, t] = chk.edge;
      done = edges.some(e => {
        if (e.data?.isGhost || e.sourceHandle !== slot) return false;
        const src = byId.get(e.source), tgt = byId.get(e.target);
        return src && tgt && !isLocked(src)
          && schema.isA(src.data.className, s) && schema.isA(tgt.data.className, t)
          && (!chk.existing || !!tgt.data.existing);
      });
    } else if (chk.node) {
      done = real.some(n =>
        !isLocked(n) &&
        schema.isA(n.data.className, chk.node) &&
        (chk.filled ?? []).every(sn => slotFilled(schema, n, sn, edges, iris)) &&
        Object.entries(chk.values ?? {}).every(([sn, v]) => String(n.data.values?.[sn] ?? '') === String(v))
      );
    }
    return { label: checkLabel(chk), hint: chk.hint ?? null, done };
  });
}

/**
 * What is wrong, per new node: required slots that are empty (links count as filled when an
 * edge exists), and values that cannot be right (problems.js).
 */
export function violationsOf(nodes, edges, schema, iris, catalog) {
  const result = [];
  for (const n of nodes) {
    if (n.type !== 'classNode' || isLocked(n) || n.data.stub) continue;
    const missing = schema.slotsOf(n.data.className)
      .filter(s => s.required && !slotFilled(schema, n, s.name, edges, iris))
      .map(s => s.name);
    const problems = nodeProblems(n, schema, catalog);
    if (missing.length || problems.length) {
      result.push({ nodeId: n.id, className: n.data.className, missing, problems });
    }
  }
  return result;
}
