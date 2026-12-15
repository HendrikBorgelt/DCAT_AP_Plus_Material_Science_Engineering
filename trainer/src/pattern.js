/**
 * Training patterns ("limited patterns" of the profile).
 *
 * A pattern file (docs/training/patterns/<id>.yaml) says which part of the profile an exercise
 * uses. Everything else is hidden, so the user only sees what the exercise is about.
 *
 *   id, title, module          what the exercise is
 *   classes:                   the classes the exercise uses; nothing else can be created
 *     <ClassName>:
 *       slots: [...]           the slots offered by "+ add field" (default: all slots)
 *       show:  [...]           the slots shown when a node is created (required slots always)
 *   start:
 *     nodes: [{class, values}] the nodes on the canvas when the exercise starts
 *   checks:                    the live checklist of the exercise
 *     - node: <ClassName>      a node of this class exists ...
 *       filled: [slot, ...]    ... and these slots have a value or a link
 *     - edge: [Source, slot, Target]
 *       label / hint           text shown in the checklist (optional)
 *   solution:                  example records; "Show example" loads them
 *     - class: <ClassName>
 *       record: {...}
 */
import { load as yamlLoad } from 'js-yaml';

export function normalizePattern(raw, schema) {
  const classes = {};
  for (const [name, spec] of Object.entries(raw.classes ?? {})) {
    if (!schema.hasClass(name)) continue;
    const all = schema.slotsOf(name);
    const allowed = spec?.slots ? new Set(spec.slots) : null;
    const required = all.filter(s => s.required).map(s => s.name);
    const identifier = schema.identifierOf(name);
    classes[name] = {
      name,
      // required slots and the identifier are always allowed
      slots: allowed
        ? all.filter(s => allowed.has(s.name) || s.required || s.name === identifier).map(s => s.name)
        : all.filter(s => !s.designates_type).map(s => s.name),
      show: spec?.show ?? [identifier, 'title'].filter(Boolean),
      required,
    };
  }
  return {
    id: raw.id,
    title: raw.title ?? raw.id,
    module: raw.module ?? null,
    classes,
    classNames: Object.keys(classes),
    start: raw.start ?? { nodes: [] },
    checks: raw.checks ?? [],
    solution: raw.solution ?? null,
  };
}

/** Slots a node of `className` may show in this pattern. */
export function allowedSlots(pattern, schema, className) {
  const spec = pattern.classes[className];
  const all = schema.slotsOf(className);
  if (!spec) return all.filter(s => !s.designates_type);
  const set = new Set(spec.slots);
  return all.filter(s => set.has(s.name));
}

/** Slots shown when a node of `className` is created. */
export function initialShown(pattern, schema, className) {
  const spec = pattern.classes[className];
  const allowed = new Set(allowedSlots(pattern, schema, className).map(s => s.name));
  const required = schema.slotsOf(className).filter(s => s.required).map(s => s.name);
  const show = spec?.show ?? [schema.identifierOf(className), 'title'];
  return [...new Set([...required, ...show])].filter(n => n && allowed.has(n));
}

/**
 * The types (subclasses) a node of `className` can be switched to: the classes of the exercise
 * with the same topmost class, that class first. Null when there is nothing to choose.
 */
export function typeFamily(pattern, schema, className) {
  const above = pattern.classNames.filter(n => schema.isA(className, n));
  const root = above.find(n => above.every(m => schema.isA(m, n)));
  const types = root ? pattern.classNames.filter(n => schema.isA(n, root)) : [];
  return types.length > 1 ? { root, types: [root, ...types.filter(n => n !== root)] } : null;
}

const patternCache = new Map();

export function loadPatternFile(url) {
  const key = String(url);
  if (!patternCache.has(key)) {
    patternCache.set(key, fetch(key).then(r => {
      if (!r.ok) throw new Error(`Could not load the exercise (${r.status}) from ${key}`);
      return r.text();
    }).then(text => yamlLoad(text)));
  }
  return patternCache.get(key);
}
