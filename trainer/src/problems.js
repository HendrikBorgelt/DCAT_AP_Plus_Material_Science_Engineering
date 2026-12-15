/**
 * Values that cannot be right, per node. The schema accepts all of these (see
 * docs/training/choices.yaml), so a validator does not report them; the workspace marks them:
 *
 *   - a field that does not go with the choice of the node (a cooling medium of a holding segment),
 *   - a unit or quantity kind that does not fit the typical unit of the slot (a rate in °C),
 *   - a value below what is possible (below absolute zero, a negative time),
 *   - two values with the same role in one slot (650 °C and 300 K).
 */
import { slotHasValue } from './io/toRecord';
import { isLocked } from './iri';

export const ROLES = ['specified', 'nominal', 'measured', 'derived'];
export const DEFAULT_ROLE = 'specified'; // a value without role, as in dp_MSE

const isNumber = v => v !== '' && v !== null && v !== undefined && !Number.isNaN(Number(v));
const oneOf = xs => (xs.length > 1 ? `${xs.slice(0, -1).join(', ')} or ${xs[xs.length - 1]}` : xs.join(''));

/** Problems of the values of one quantity slot, as texts. */
export function quantityProblems(slot, value, catalog) {
  const rule = catalog.quantityRule(slot);
  const rows = (Array.isArray(value) ? value : []).filter(r => slotHasValue(slot, [r]));
  const out = [];
  for (const r of rows) {
    if (r.unit && rule.units && !rule.units.some(u => u.id === r.unit)) {
      const fit = rule.units.map(u => catalog.unitSymbol(u.id)).filter(Boolean);
      const symbol = catalog.unitSymbol(r.unit) || catalog.unitLabel(r.unit);
      out.push(`“${symbol}” is not a unit of ${catalog.kindLabel(rule.kind)}: use ${oneOf(fit.slice(0, 5))}.`);
      continue;
    }
    if (r.has_quantity_type && rule.kinds && !rule.kinds.includes(r.has_quantity_type)) {
      out.push(`The quantity kind “${catalog.kindLabel(r.has_quantity_type)}” does not fit: it is ${oneOf(rule.kinds.map(catalog.kindLabel))}.`);
    }
    const unitMin = catalog.unitMinimum(r.unit);
    const min = unitMin ?? catalog.kindMinimum(r.has_quantity_type);
    if (min !== null && isNumber(r.value) && Number(r.value) < min) {
      out.push(unitMin !== null
        ? `Not possible: absolute zero is ${min} ${catalog.unitSymbol(r.unit)}.`
        : `A ${catalog.kindLabel(r.has_quantity_type)} cannot be negative.`);
    }
  }
  if (!rule.several) {
    const roles = rows.map(r => r.value_role || DEFAULT_ROLE);
    const twice = roles.find((r, i) => roles.indexOf(r) !== i);
    if (twice) out.push(`Two “${twice}” values contradict each other: keep one, or give them different roles.`);
  }
  return out;
}

/** Problems of a node: [{ slot, text, misfit }] (misfit: the field does not go with the choice). */
export function nodeProblems(node, schema, catalog) {
  if (node.type !== 'classNode' || isLocked(node) || node.data.stub) return [];
  const { className, values = {} } = node.data;
  const choice = catalog.choiceOf(className);
  const out = [];
  for (const slot of schema.slotsOf(className)) {
    const v = values[slot.name];
    if (!slotHasValue(slot, v)) continue;
    if (choice && !choice.fits(slot.name, values)) {
      out.push({ slot: slot.name, text: `Does not go with ${choice.slot}: ${values[choice.slot]}.`, misfit: true });
    } else if (slot.kind === 'quantity') {
      for (const text of quantityProblems(slot, v, catalog)) out.push({ slot: slot.name, text });
    }
  }
  return out;
}
