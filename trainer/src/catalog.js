/**
 * The simulated registry and vocabulary of the exercises.
 *
 * In real use, records are described once and then referred to by their IRI: a machine of the
 * machine pool, the SOP a run follows, the wall a specimen was cut from. The workspace shows this
 * with records that "already exist" and can be picked instead of being described again:
 *
 *   - the registry: docs/training/schema/catalog.json, written by scripts/gen_trainer_schema.py
 *     from the example registries and docs/training/registry.yaml;
 *   - your records: what you built in the other exercises (kept in this browser).
 *
 * The same file holds the vocabulary of the drop-down lists: terms per slot (type, ...), units
 * and quantity kinds.
 */
import { isLinkSlot } from './schema/model';
import { computeIris } from './iri';
import { ownRecords } from './io/toRecord';

export const STORAGE_PREFIX = 'dp_mse-trainer:';

const catalogCache = new Map();

export function loadCatalog(url) {
  const key = String(url);
  if (!catalogCache.has(key)) {
    catalogCache.set(key, fetch(key).then(r => {
      if (!r.ok) throw new Error(`Could not load the registry (${r.status}) from ${key}`);
      return r.json();
    }));
  }
  return catalogCache.get(key);
}

/** Records the user made in the other exercises (saved graphs in localStorage). */
export function readOwnRecords(schema, exceptPatternId) {
  const out = [];
  let keys = [];
  try {
    keys = Object.keys(localStorage).filter(k => k.startsWith(STORAGE_PREFIX));
  } catch {
    return out; // storage blocked
  }
  for (const key of keys) {
    const patternId = key.slice(STORAGE_PREFIX.length);
    if (patternId === exceptPatternId) continue;
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      const nodes = (saved?.nodes ?? []).filter(n => schema.hasClass(n.data?.className));
      const edges = saved?.edges ?? [];
      const iris = computeIris(nodes, edges, schema);
      for (const r of ownRecords(nodes, edges, schema, iris)) {
        out.push({ ...r, origin: 'yours', exercise: saved.title ?? patternId, exerciseId: patternId });
      }
    } catch {
      /* a broken save is skipped */
    }
  }
  return out;
}

function sameFamily(schema, a, b) {
  return schema.isA(a, b) || schema.isA(b, a);
}

export function createCatalog(raw, schema, own = []) {
  const registry = (raw?.records ?? []).map(r => ({ ...r, origin: 'registry' }));
  // your records come first; a record of yours with the IRI of a registry record replaces it
  const ownIris = new Set(own.map(r => r.iri));
  const records = [...own, ...registry.filter(r => !ownIris.has(r.iri))];
  const byIri = new Map(records.map(r => [r.iri, r]));
  const units = raw?.units ?? [];
  const kinds = raw?.kinds ?? [];
  const unitById = new Map(units.map(u => [u.id, u]));
  const kindById = new Map(kinds.map(k => [k.id, k]));
  const unitByUcum = new Map(units.filter(u => u.ucum).map(u => [u.ucum, u]));
  const several = new Set(raw?.several_values ?? []);

  return {
    records,
    byIri,
    get: iri => byIri.get(iri) ?? null,

    /** Existing records of `className` or one of its subclasses. */
    candidates(className) {
      return records.filter(r => schema.isA(r.class, className));
    },

    /** Existing records that a link slot of `className` can point to. */
    candidatesForSlot(className, slotName) {
      const slot = schema.slot(className, slotName);
      if (!slot || !isLinkSlot(slot)) return [];
      const ranges = slot.ranges ?? [slot.range];
      return records.filter(r => ranges.some(rg => schema.isA(r.class, rg)));
    },

    /** Terms for a term slot: the ones used with classes of the same family first. */
    terms(slotName, className) {
      const all = raw?.terms?.[slotName] ?? [];
      const fit = all.filter(t => !t.classes?.length || t.classes.some(c => sameFamily(schema, c, className)));
      return fit.length ? fit : all;
    },

    units,
    kinds,
    unitsForKind(kindId) {
      if (!kindId) return { fit: [], other: units };
      const fit = units.filter(u => u.kinds.includes(kindId));
      return { fit, other: units.filter(u => !u.kinds.includes(kindId)) };
    },
    unitLabel: id => unitById.get(id)?.label || (id ?? '').replace(/^unit:/, ''),
    unitSymbol: id => unitById.get(id)?.symbol ?? (id ?? '').replace(/^unit:/, ''),
    kindLabel: id => kindById.get(id)?.label || (id ?? '').replace(/^quantitykind:/, ''),

    /**
     * What the form offers for a quantity slot. The schema states a typical unit for most of
     * them (slot.unit, a UCUM code): only its quantity kind and the units of that kind fit.
     * Slots without typical unit are open (kinds and units are null).
     */
    quantityRule(slot) {
      const typical = slot.unit ? unitByUcum.get(slot.unit) : null;
      const usual = raw?.quantity_kinds?.[slot.name] ?? '';
      let fit = null;
      if (typical) fit = typical.kinds.includes(usual) ? [usual] : typical.kinds;
      return {
        kinds: fit,
        kind: fit && !fit.includes(usual) ? fit[0] : usual,
        units: fit && units.filter(u => u.kinds.some(k => fit.includes(k))),
        unit: typical?.id ?? '',
        several: several.has(slot.name),
      };
    },

    /** The lowest possible value in a unit (absolute zero) or of a quantity kind, or null. */
    unitMinimum: id => unitById.get(id)?.min ?? null,
    kindMinimum: id => kindById.get(id)?.min ?? null,

    /**
     * The choice that decides which fields of a class make sense (docs/training/choices.yaml),
     * or null: { slot, label, options, fieldsOf(value), fits(slotName, values), dependsOnChoice }.
     */
    choiceOf(className) {
      const base = [className, ...(schema.cls(className)?.ancestors ?? [])].find(c => raw?.choices?.[c]);
      const slot = base && schema.slot(className, raw.choices[base].choose);
      if (!slot) return null;
      const { label, fields } = raw.choices[base];
      const dependent = new Set(Object.values(fields).flat());
      return {
        slot: slot.name,
        label: label ?? slot.name,
        options: schema.enumValues(slot.range),
        fieldsOf: value => fields[value] ?? [],
        dependsOnChoice: slotName => dependent.has(slotName),
        fits(slotName, values) {
          const value = values?.[slot.name];
          return !dependent.has(slotName) || !value || (fields[value] ?? []).includes(slotName);
        },
      };
    },
  };
}
