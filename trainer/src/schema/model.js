/**
 * Schema model of the trainer.
 *
 * Reads docs/training/schema/dp_mse.json (written by scripts/gen_trainer_schema.py) and answers
 * the questions the user interface asks: which slots a class has, how each slot is shown, and
 * which classes may be the target of a link.
 *
 * Slot kinds (see the generator for the full table):
 *   value, enum, curie        → a field on the node
 *   term                      → a small sub-form on the node (DefinedTerm: id + title)
 *   quantity, quality         → value rows on the node (value, unit, quantity kind)
 *   object                    → a solid edge to a node that is written in place (inlined)
 *   reference                 → a dashed edge to a record that is referenced by IRI
 */

export const LINK_KINDS = new Set(['object', 'reference']);

export function isLinkSlot(slot) {
  return LINK_KINDS.has(slot?.kind);
}

export function createSchemaModel(raw) {
  const classes = raw.classes ?? {};
  const enums = raw.enums ?? {};
  const slotDescriptions = raw.slot_descriptions ?? {};
  const slotCache = new Map();

  function cls(name) {
    return classes[name] ?? null;
  }

  /** All slots of a class, each with its description filled in. */
  function slotsOf(className) {
    if (slotCache.has(className)) return slotCache.get(className);
    const c = cls(className);
    const slots = (c?.slots ?? []).map(s => ({
      ...s,
      description: s.description ?? slotDescriptions[s.name] ?? '',
    }));
    slotCache.set(className, slots);
    return slots;
  }

  function slot(className, slotName) {
    return slotsOf(className).find(s => s.name === slotName) ?? null;
  }

  /** True if `child` is `parent` or inherits from it (is_a or mixin). */
  function isA(child, parent) {
    if (child === parent) return true;
    return cls(child)?.ancestors?.includes(parent) ?? false;
  }

  /** Classes that can be the target of a link slot, limited to `allowed` when given. */
  function targetClasses(className, slotName, allowed = null) {
    const s = slot(className, slotName);
    if (!s || !isLinkSlot(s)) return [];
    const ranges = s.ranges ?? [s.range];
    const pool = allowed ?? Object.keys(classes).filter(n => !classes[n].mixin && !classes[n].abstract);
    return pool.filter(n => ranges.some(r => isA(n, r)));
  }

  function enumValues(enumName) {
    return enums[enumName]?.values ?? [];
  }

  function identifierOf(className) {
    return cls(className)?.identifier ?? null;
  }

  return {
    raw,
    name: raw.name,
    version: raw.version,
    cls,
    slotsOf,
    slot,
    isA,
    targetClasses,
    enumValues,
    identifierOf,
    hasClass: name => name in classes,
  };
}

// ── Loading (cached per URL) ──────────────────────────────────────────────────

const schemaCache = new Map();

export function loadSchema(url) {
  const key = String(url);
  if (!schemaCache.has(key)) {
    schemaCache.set(key, fetch(key).then(r => {
      if (!r.ok) throw new Error(`Could not load the schema (${r.status}) from ${key}`);
      return r.json();
    }).then(createSchemaModel));
  }
  return schemaCache.get(key);
}
