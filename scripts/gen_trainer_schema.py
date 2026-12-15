"""Generate the schema file of the training pages and check the training patterns.

The training workspace (``trainer/``, built into ``docs/training/app/``) needs to know, for every
class, which slots it has and how to show each slot. The compiled JSON Schema loses part of that
(abstract classes, inheritance, inlined or referenced), so this script reads the LinkML schema with
SchemaView and writes a compact JSON file made for the user interface:

    docs/training/schema/dp_mse.json

Every slot of a class gets one of these kinds:

=============  ===========================================================  ======================
kind           range                                                        shown as
=============  ===========================================================  ======================
``value``      a type (string, float, datetime, uriorcurie, ...)             input field
``enum``       an enumeration                                               drop-down list
``term``       an inlined class without links (DefinedTerm, Identifier)     small sub-form
``curie``      a referenced class without links (unit, quantity kind)       input for a CURIE
``quantity``   QuantitativeAttribute or a subclass (Quantity)               value, unit, kind
``quality``    QualitativeAttribute or a subclass                           value
``object``     an inlined class with links (realized_plan, ...)            solid edge to a node
``reference``  a class referenced by IRI (used_machine, ...)                dashed edge to a node
=============  ===========================================================  ======================

It also writes the simulated registry and vocabulary of the exercises:

    docs/training/schema/catalog.json

- ``records``: records that "already exist" and can be picked by IRI (machines, SOPs, ...):
  the example registries ``tests/data/valid/Registry-*.yaml``, a few more example records,
  and ``docs/training/registry.yaml``;
- ``terms``: per slot, the terms the example records use (``type``, ...), plus the terms of
  ``docs/training/vocabulary.yaml``;
- ``units``, ``kinds`` and ``quantity_kinds``: the units and quantity kinds of the drop-down
  lists, and the usual quantity kind of each quantity slot;
- ``choices``: the choices that decide which fields of a class are shown
  (``docs/training/choices.yaml``).

The script also checks the patterns in ``docs/training/patterns/*.yaml``: the classes and slots
they name must exist, their example solutions must be valid records, and the IRIs the solutions
refer to must be in the simulated registry. ``docs/training/registry.yaml`` must be a valid
Registry record. The example records must follow ``choices.yaml``, and use units that fit the
typical unit the schema states for the slot.

Usage:
    uv run python scripts/gen_trainer_schema.py           # write the schema file, check patterns
    uv run python scripts/gen_trainer_schema.py --check   # only check (exit 1 on problems)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml
from linkml_runtime.utils.schemaview import SchemaView

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "src/dp_mse/schema/dp_mse.yaml"
TRAINING = ROOT / "docs/training"
OUT = TRAINING / "schema/dp_mse.json"
CATALOG_OUT = TRAINING / "schema/catalog.json"
PATTERNS = TRAINING / "patterns"
REGISTRY_EXTRA = TRAINING / "registry.yaml"
VOCABULARY = TRAINING / "vocabulary.yaml"
CHOICES = TRAINING / "choices.yaml"
EXAMPLES = ROOT / "tests/data/valid"
# example records outside the registries that are part of the simulated registry
CATALOG_FILES = ["HeatTreatmentProcedure-001.yaml", "ModelCalibration-001.yaml"]

NUMERIC_TYPES = {"integer", "float", "double", "decimal", "nonNegativeInteger"}


def short_module(sv: SchemaView, element_name: str) -> str:
    """Name of the schema file an element comes from, e.g. 'core' or 'dcat_ap_plus'."""
    el = sv.get_element(element_name)
    src = (el.from_schema or "").rstrip("/")
    tail = src.split("/")[-1]
    return tail.replace("dp_mse_", "").replace("dp_MSE", "dp_mse")


def is_plain_class(sv: SchemaView, cname: str) -> bool:
    """True for classes whose slots are all types or enums (DefinedTerm, Identifier, ...)."""
    types, enums = set(sv.all_types()), set(sv.all_enums())
    return all(
        s.range in types or s.range in enums for s in sv.class_induced_slots(cname)
    )


def slot_kind(sv: SchemaView, slot, ranges: list[str], cache: dict) -> str:
    types, enums, classes = (
        set(sv.all_types()),
        set(sv.all_enums()),
        set(sv.all_classes()),
    )
    rng = ranges[0] if ranges else "string"
    if rng in types or rng not in classes and rng not in enums:
        return "value"
    if rng in enums:
        return "enum"
    ancestors = set(sv.class_ancestors(rng))
    if "QuantitativeAttribute" in ancestors:
        return "quantity"
    if "QualitativeAttribute" in ancestors:
        return "quality"
    if rng not in cache:
        cache[rng] = is_plain_class(sv, rng)
    inlined = bool(sv.is_inlined(slot))
    if cache[rng]:
        return "term" if inlined else "curie"
    return "object" if inlined else "reference"


def build(sv: SchemaView) -> dict:
    types = set(sv.all_types())
    plain_cache: dict[str, bool] = {}
    slot_descriptions: dict[str, str] = {}
    classes = {}
    for cname, cls in sorted(sv.all_classes().items()):
        induced = sv.class_induced_slots(cname)
        identifier = sv.get_identifier_slot(cname)
        slots = []
        for s in induced:
            ranges = [a.range for a in (s.any_of or []) if a.range] or [
                s.range or "string"
            ]
            kind = slot_kind(sv, s, ranges, plain_cache)
            entry = {"name": s.name, "range": ranges[0], "kind": kind}
            if len(ranges) > 1:
                entry["ranges"] = ranges
            if s.multivalued:
                entry["multivalued"] = True
            if s.required:
                entry["required"] = True
            if s.recommended:
                entry["recommended"] = True
            if s.designates_type:
                entry["designates_type"] = True
            if kind == "value" and ranges[0] in types:
                entry["type"] = "number" if ranges[0] in NUMERIC_TYPES else ranges[0]
            if kind == "quantity" and s.unit and s.unit.ucum_code:
                entry["unit"] = s.unit.ucum_code  # the typical unit, a hint for forms
            desc = (s.description or "").strip()
            base = slot_descriptions.setdefault(s.name, desc)
            if desc and desc != base:
                entry["description"] = desc
            slots.append(entry)
        classes[cname] = {
            "description": (cls.description or "").strip(),
            "module": short_module(sv, cname),
            "is_a": cls.is_a,
            "mixins": list(cls.mixins or []),
            "ancestors": [a for a in sv.class_ancestors(cname) if a != cname],
            "abstract": bool(cls.abstract),
            "mixin": bool(cls.mixin),
            "identifier": identifier.name if identifier else None,
            "slots": slots,
        }
    enums = {}
    for ename, enum in sorted(sv.all_enums().items()):
        enums[ename] = {
            "description": (enum.description or "").strip(),
            "values": [
                {
                    "text": pv.text,
                    **(
                        {"description": pv.description.strip()}
                        if pv.description
                        else {}
                    ),
                }
                for pv in (enum.permissible_values or {}).values()
            ],
        }
    return {
        "name": sv.schema.name,
        "id": sv.schema.id,
        "version": sv.schema.version,
        "prefixes": {
            p.prefix_prefix: p.prefix_reference for p in sv.schema.prefixes.values()
        },
        "slot_descriptions": slot_descriptions,
        "classes": classes,
        "enums": enums,
    }


# ── Simulated registry and vocabulary ──────────────────────────────────────────


def load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def file_class(path: Path) -> str:
    """Class of an example file: 'Registry-uc1-....yaml' -> 'Registry'."""
    return "Registry" if path == REGISTRY_EXTRA else path.name.split("-")[0]


def child_class(classes: dict, item: dict, rng: str) -> str:
    rt = item.get("record_type")
    return rt if rt in classes else rng


def walk(classes: dict, record: dict, cname: str, visit, visit_object=None) -> None:
    """Call visit(class, slot, item) for every value of a record that is not an object,
    and visit_object(class, record) for the record and every object inside it."""
    slots = {s["name"]: s for s in classes.get(cname, {}).get("slots", [])}
    if visit_object:
        visit_object(cname, record or {})
    for key, value in (record or {}).items():
        slot = slots.get(key)
        if not slot:
            continue
        for item in value if isinstance(value, list) else [value]:
            if slot["kind"] == "object" and isinstance(item, dict):
                cls = child_class(classes, item, slot["range"])
                walk(classes, item, cls, visit, visit_object)
            else:
                visit(cname, slot, item)


def catalog_entries(classes: dict, record: dict, cname: str, source: str) -> list:
    """Records with an IRI; a Registry contributes the records in its lists."""
    if cname == "Registry":
        out = []
        for slot in classes["Registry"]["slots"]:
            for item in record.get(slot["name"]) or []:
                if isinstance(item, dict):
                    cls = child_class(classes, item, slot["range"])
                    out += catalog_entries(classes, item, cls, source)
        return out
    if not isinstance(record, dict) or not record.get("id"):
        return []
    rec = {k: v for k, v in record.items() if k != "record_type"}
    title = rec.get("title")
    if isinstance(title, list):
        title = title[0] if title else ""
    entry = {"iri": rec["id"], "class": cname, "title": title or "", "source": source}
    return [{**entry, "record": rec}]


def words(curie: str) -> str:
    """'quantitykind:VolumeFlowRate' -> 'volume flow rate'."""
    tail = curie.split(":")[-1]
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", tail).lower()


def build_catalog(data: dict) -> dict:
    classes = data["classes"]
    sources = [EXAMPLES / f for f in sorted(p.name for p in EXAMPLES.glob("Registry-*"))]
    sources += [EXAMPLES / f for f in CATALOG_FILES] + [REGISTRY_EXTRA]
    records, seen = [], set()
    for path in sources:
        source = path.relative_to(ROOT).as_posix()
        for e in catalog_entries(classes, load_yaml(path), file_class(path), source):
            if e["iri"] not in seen:
                seen.add(e["iri"])
                records.append(e)

    terms: dict[str, dict] = {}
    slot_kinds: dict[str, Counter] = {}
    unit_kinds: dict[str, set] = {}

    def add_term(slot_name, item, cname=None):
        t = terms.setdefault(slot_name, {}).setdefault(
            item["id"], {"id": item["id"], "title": "", "classes": set()}
        )
        t["title"] = t["title"] or item.get("title") or ""
        if cname:
            t["classes"].add(cname)

    def visit(cname, slot, item):
        if not isinstance(item, dict):
            return
        if slot["kind"] == "term" and item.get("id"):
            add_term(slot["name"], item, cname)
        elif slot["kind"] == "quantity":
            unit, kind = item.get("unit"), item.get("has_quantity_type")
            if kind:
                slot_kinds.setdefault(slot["name"], Counter())[kind] += 1
            if unit:
                unit_kinds.setdefault(unit, set()).update([kind] if kind else [])

    for path in sorted(EXAMPLES.glob("*.yaml")) + [REGISTRY_EXTRA]:
        record = load_yaml(path)
        if isinstance(record, dict) and file_class(path) in classes:
            walk(classes, record, file_class(path), visit)

    vocab = load_yaml(VOCABULARY) or {}
    for slot_name, items in (vocab.get("terms") or {}).items():
        for item in items:
            add_term(slot_name, item)
    unit_specs = {}
    for unit, spec in (vocab.get("units") or {}).items():
        spec = unit_specs[unit] = dict(spec or {})
        spec["kinds"] = [f"quantitykind:{k}" for k in spec.get("kinds") or []]
        unit_kinds.setdefault(unit, set()).update(spec["kinds"])
    for slot_name, kind in (vocab.get("quantity_kinds") or {}).items():
        slot_kinds[slot_name] = Counter({f"quantitykind:{kind}": 1})
    all_kinds = {k for ks in unit_kinds.values() for k in ks}
    all_kinds |= {k for c in slot_kinds.values() for k in c}
    non_negative = set(vocab.get("non_negative") or [])

    return {
        "records": records,
        "terms": {
            slot: sorted(
                (
                    {**t, "classes": sorted(t["classes"])}
                    for t in by_id.values()
                ),
                key=lambda t: (t["title"] or t["id"]).lower(),
            )
            for slot, by_id in sorted(terms.items())
        },
        # the usual quantity kind of a slot, when the examples agree on one
        "quantity_kinds": {
            slot: next(iter(c))
            for slot, c in sorted(slot_kinds.items())
            if len(c) == 1
        },
        "units": [
            unit_entry(u, unit_specs.get(u, {}), ks)
            for u, ks in sorted(unit_kinds.items())
        ],
        "kinds": [
            {
                "id": k,
                "label": words(k),
                **({"min": 0} if k.split(":")[-1] in non_negative else {}),
            }
            for k in sorted(all_kinds)
        ],
        "several_values": vocab.get("several_values") or [],
        "choices": load_yaml(CHOICES) or {},
    }


def unit_entry(unit: str, spec: dict, kinds: set) -> dict:
    """A unit of the drop-down lists; its usual quantity kind comes first."""
    usual = spec.get("kinds") or []
    entry = {
        "id": unit,
        "label": spec.get("label", ""),
        "symbol": spec.get("symbol", unit.split(":")[-1]),
        "kinds": usual + sorted(kinds - set(usual)),
    }
    entry.update({k: spec[k] for k in ("ucum", "min") if k in spec})
    return entry


# ── Checks of the choices and units ────────────────────────────────────────────


def check_choices(data: dict, catalog: dict) -> list[str]:
    """choices.yaml must name classes, slots and choices of the schema."""
    problems = []
    where = CHOICES.relative_to(ROOT).as_posix()
    for cname, spec in catalog["choices"].items():
        if cname not in data["classes"]:
            problems.append(f"{where}: unknown class {cname}")
            continue
        slots = {s["name"]: s for s in data["classes"][cname]["slots"]}
        choose = slots.get(spec.get("choose"))
        if not choose or choose["kind"] != "enum":
            problems.append(f"{where}: {cname}: 'choose' must name an enumeration slot")
            continue
        choices = {v["text"] for v in data["enums"][choose["range"]]["values"]}
        fields = spec.get("fields") or {}
        for c in sorted(choices ^ set(fields)):
            problems.append(f"{where}: {cname}: choice {c} is missing or unknown")
        for name in sorted({n for ns in fields.values() for n in ns} - set(slots)):
            problems.append(f"{where}: {cname} has no slot {name}")
    return problems


def check_values(where: str, data: dict, catalog: dict, entries: list) -> list[str]:
    """Records must follow choices.yaml, and their units must fit the typical units."""
    problems = []
    classes, choices = data["classes"], catalog["choices"]
    kinds_of = {u["id"]: set(u["kinds"]) for u in catalog["units"]}
    by_ucum = {u["ucum"]: u["id"] for u in catalog["units"] if "ucum" in u}

    def visit_object(cname, record):
        for base in [cname, *classes.get(cname, {}).get("ancestors", [])]:
            spec = choices.get(base)
            chosen = record.get(spec["choose"]) if spec else None
            if not chosen:
                continue
            dependent = {n for ns in spec["fields"].values() for n in ns}
            for name in sorted(dependent - set(spec["fields"].get(chosen) or [])):
                if name in record:
                    problems.append(
                        f"{where}: {cname}: {name} does not go with {chosen}"
                    )

    def visit(cname, slot, item):
        typical = by_ucum.get(slot.get("unit"))
        unit = item.get("unit") if isinstance(item, dict) else None
        if typical and unit and not kinds_of[typical] & kinds_of.get(unit, set()):
            problems.append(f"{where}: {cname}.{slot['name']}: unit {unit} does not fit")

    for cname, record in entries:
        walk(classes, record, cname, visit, visit_object)
    return problems


# ── Pattern checks ─────────────────────────────────────────────────────────────


def ids_in(value) -> set:
    """Every 'id' of a record and of the objects written inside it."""
    if isinstance(value, list):
        return set().union(*(ids_in(v) for v in value)) if value else set()
    if not isinstance(value, dict):
        return set()
    own = {value["id"]} if isinstance(value.get("id"), str) else set()
    return own.union(*(ids_in(v) for v in value.values()))


def check_references(where: str, pattern: dict, data: dict, catalog: dict) -> list[str]:
    """IRIs that a solution refers to must be in the solution or the simulated registry."""
    solution = pattern.get("solution") or []
    known = {r["iri"] for r in catalog["records"]} | ids_in(
        [r.get("record") for r in solution]
    )
    missing = set()

    def visit(cname, slot, item):
        if slot["kind"] == "reference" and isinstance(item, str) and item not in known:
            missing.add(item)

    for rec in solution:
        if rec.get("class") in data["classes"]:
            walk(data["classes"], rec.get("record") or {}, rec["class"], visit)
    return [
        f"{where}: solution refers to {iri}, which is not in the simulated registry"
        for iri in sorted(missing)
    ]


def check_patterns(sv: SchemaView, data: dict, catalog: dict) -> list[str]:
    """Check every pattern file; return a list of problems."""
    problems = check_solution(
        REGISTRY_EXTRA.relative_to(ROOT).as_posix(),
        {"solution": [{"class": "Registry", "record": load_yaml(REGISTRY_EXTRA)}]},
    )
    classes = data["classes"]
    problems += check_choices(data, catalog)
    if not problems:
        for path in [*sorted(EXAMPLES.glob("*.yaml")), REGISTRY_EXTRA]:
            record, cname = load_yaml(path), file_class(path)
            if isinstance(record, dict) and cname in classes:
                where = path.relative_to(ROOT).as_posix()
                problems += check_values(where, data, catalog, [(cname, record)])
    for path in sorted(PATTERNS.glob("*.yaml")):
        where = path.relative_to(ROOT).as_posix()
        pattern = yaml.safe_load(path.read_text(encoding="utf-8"))
        allowed = pattern.get("classes") or {}
        for cname, spec in allowed.items():
            if cname not in classes:
                problems.append(f"{where}: unknown class {cname}")
                continue
            names = {s["name"] for s in classes[cname]["slots"]}
            for key in ("slots", "show"):
                for sname in (spec or {}).get(key) or []:
                    if sname not in names:
                        problems.append(f"{where}: {cname} has no slot {sname} ({key})")
        for node in (pattern.get("start") or {}).get("nodes") or []:
            if node.get("class") not in allowed:
                problems.append(
                    f"{where}: start node class {node.get('class')} not in classes"
                )
        for chk in pattern.get("checks") or []:
            for cname in (
                chk.get("node"),
                *(chk.get("edge") or [None, None, None])[0::2],
            ):
                if cname and cname not in allowed:
                    problems.append(
                        f"{where}: check names class {cname} that is not in classes"
                    )
            if chk.get("edge"):
                src, slot, _ = chk["edge"]
                if src in classes and slot not in {
                    s["name"] for s in classes[src]["slots"]
                }:
                    problems.append(f"{where}: {src} has no slot {slot} (check)")
            if chk.get("node") in classes:
                names = {s["name"] for s in classes[chk["node"]]["slots"]}
                for sname in [*(chk.get("filled") or []), *(chk.get("values") or {})]:
                    if sname not in names:
                        problems.append(
                            f"{where}: {chk['node']} has no slot {sname} (check)"
                        )
        problems += check_solution(where, pattern)
        problems += check_references(where, pattern, data, catalog)
        solution = pattern.get("solution") or []
        entries = [(r.get("class"), r.get("record") or {}) for r in solution]
        problems += check_values(where, data, catalog, entries)
        problems += check_units(where, allowed, data, catalog)
    return problems


def check_units(where: str, allowed: dict, data: dict, catalog: dict) -> list[str]:
    """The typical unit of every quantity slot of an exercise must be in the vocabulary."""
    known = {u.get("ucum") for u in catalog["units"]}
    missing = set()
    for cname, spec in allowed.items():
        names = (spec or {}).get("slots")
        for slot in data["classes"].get(cname, {}).get("slots", []):
            if names is None or slot["name"] in names:
                if slot.get("unit") and slot["unit"] not in known:
                    missing.add((slot["name"], slot["unit"]))
    return [
        f"{where}: vocabulary.yaml has no unit with the UCUM code {unit} ({name})"
        for name, unit in sorted(missing)
    ]


def check_solution(where: str, pattern: dict) -> list[str]:
    """Validate the example solution of a pattern with the LinkML validator."""
    solution = pattern.get("solution")
    if not solution:
        return []
    try:
        from linkml.validator import validate
    except ImportError:  # linkml is a dev dependency; the runtime alone cannot validate
        return []
    problems = []
    records = solution if isinstance(solution, list) else [solution]
    for rec in records:
        target = rec.get("class")
        record = rec.get("record")
        if not target or record is None:
            problems.append(f"{where}: solution entries need 'class' and 'record'")
            continue
        report = validate(record, str(SCHEMA), target)
        for res in report.results:
            problems.append(f"{where}: solution {target}: {res.message}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="only check, do not write")
    args = parser.parse_args()

    sv = SchemaView(str(SCHEMA))
    data = build(sv)
    catalog = build_catalog(data)
    outputs = {
        OUT: json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n",
        CATALOG_OUT: json.dumps(catalog, ensure_ascii=False, separators=(",", ":"))
        + "\n",
    }
    for path, text in outputs.items():
        name = path.relative_to(ROOT).as_posix()
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            print(f"wrote {name} ({len(text) // 1024} KiB)")
        elif not path.exists() or path.read_text(encoding="utf-8") != text:
            print(f"{name} is out of date: run without --check")
            return 1

    problems = check_patterns(sv, data, catalog)
    for p in problems:
        print(p)
    n = len(list(PATTERNS.glob("*.yaml")))
    print(f"checked {n} pattern(s): {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
