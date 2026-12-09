"""Generate the reference part of the module pages (docs/modules/<module>.md).

Each module page has a hand-written part (purpose, diagrams, patterns) and a generated part. This
script rewrites only the text between the two markers

    <!-- BEGIN GENERATED REFERENCE -->
    <!-- END GENERATED REFERENCE -->

with a reference built from the schema:

- every class of the module, grouped by kind, with its own slots (range, cardinality, unit,
  description, mappings), the classes it inherits from and the records that hold it;
- a small diagram for classes with several links to other records;
- the examples in tests/data/valid/ that use the class;
- every enumeration (vocabulary) of the module with its values.

The slots a class inherits from a parent class or takes from a mixin are not repeated: the reference
links to the section of that parent or mixin instead.

Usage:
    uv run python scripts/gen_module_docs.py           # rewrite the pages
    uv run python scripts/gen_module_docs.py --check   # exit 1 if a page is out of date
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml
from linkml_runtime.utils.schemaview import SchemaView

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "src/dp_mse/schema/dp_mse.yaml"
PAGES = ROOT / "docs/modules"
EXAMPLES = ROOT / "tests/data/valid"
REPO_BLOB = "https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/"
SCHEMA_ID_PART = "/dp_MSE/"

MODULES = ["core", "deposition", "processing", "monitoring", "characterization", "simulation"]
BEGIN = "<!-- BEGIN GENERATED REFERENCE -->"
END = "<!-- END GENERATED REFERENCE -->"

# Order and wording of the class groups on every page.
GROUPS = [
    ("activities", "Activities and datasets",
     "What happened (activities) and what was published (datasets)."),
    ("plans", "Plans: procedures and configurations",
     "Templates (standard procedures, standard configurations) and the run nodes based on them."),
    ("things", "Equipment, materials and parts",
     "Records with an IRI of their own, kept in the registry and referenced from activities."),
    ("values", "Values", "Value nodes for numbers with unit and role."),
    ("parts", "Parts of records",
     "Records without an IRI of their own. They are written in place, inside the record that holds them."),
    ("mixins", "Setting bundles (mixins)",
     "Slots shared by several classes. A mixin is never written on its own: its slots appear on the "
     "classes that use it."),
    ("registry", "Registry", "The container for records that are described once and referenced."),
]

# Slots of DCAT-AP+ classes worth naming for orientation (the rest is DCAT-AP+ detail).
INHERITED_SHOWN = ["id", "title", "description", "type", "has_part", "part_of",
                   "has_quantitative_attribute", "has_qualitative_attribute", "was_generated_by",
                   "had_input_entity", "had_output_entity", "carried_out_by", "realized_plan",
                   "evaluated_entity", "evaluated_activity", "is_about_entity", "is_about_activity",
                   "started_at_time", "ended_at_time", "other_identifier"]

# Ranges that are values rather than records: not drawn as relations in the diagrams.
VALUE_RANGES = {"Quantity", "QualitativeAttribute", "QuantitativeAttribute", "DefinedTerm", "Document",
                "Agent", "Standard"}
# Slots every procedure narrows to itself; explained once in the design patterns, not drawn.
NOT_DRAWN = {"based_on", "previous_version"}
GENERIC_SLOTS = {"has_quantitative_attribute", "has_qualitative_attribute"}
MAPPING_KINDS = [("exact_mappings", "exact"), ("close_mappings", "close"), ("broad_mappings", "broad"),
                 ("narrow_mappings", "narrow"), ("related_mappings", "related")]
EMBED_MAX_LINES = 90
EMBED_MAX_FILES = 2
OTHER_MAX_FILES = 5
LONG_ENUM = 30


# ─── small helpers ───────────────────────────────────────────────────────────────────────────────

def text(value) -> str:
    """One line of text, safe inside a Markdown table cell."""
    if not value:
        return ""
    s = " ".join(str(value).split())
    s = s.replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;")
    return s


def first_sentence(value) -> str:
    """The first sentence, cut at a full stop outside parentheses."""
    s = " ".join(str(value or "").split())
    s = s.replace("e.g.", "e․g․").replace("i.e.", "i․e․").replace("etc.", "etc․")
    depth = 0
    for i, ch in enumerate(s):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == "." and depth == 0 and (i + 1 == len(s) or s[i + 1] == " "):
            s = s[: i + 1]
            break
    return text(s.replace("․", "."))


def anchor(name: str) -> str:
    return name.lower()


def annotation(element, key: str):
    ann = getattr(element, "annotations", None) or {}
    a = ann.get(key) if hasattr(ann, "get") else None
    return getattr(a, "value", a) if a is not None else None


def mappings(element) -> str:
    parts = []
    for attr, label in MAPPING_KINDS:
        vals = list(getattr(element, attr, None) or [])
        if vals:
            parts.append(f"{label} " + ", ".join(f"`{v}`" for v in vals))
    return "; ".join(parts)


# ─── the schema, seen per module ─────────────────────────────────────────────────────────────────

class Reference:
    def __init__(self, sv: SchemaView):
        self.sv = sv
        self.classes = sv.all_classes()
        self.enums = sv.all_enums()
        self.types = set(sv.all_types())
        self._ids: dict[str, bool] = {}
        self.module_of = {}
        for name, c in self.classes.items():
            self.module_of[name] = self._module(c)
        for name, e in self.enums.items():
            self.module_of[name] = self._module(e)
        self.used_by_mixin = defaultdict(list)
        self.children = defaultdict(list)
        for name, c in self.classes.items():
            for m in c.mixins or []:
                self.used_by_mixin[m].append(name)
            if c.is_a:
                self.children[c.is_a].append(name)
        self.holders = self._holders()
        self.enum_users = self._enum_users()
        self.examples = self._examples()

    @staticmethod
    def _module(element) -> str | None:
        src = element.from_schema or ""
        if SCHEMA_ID_PART not in src:
            return None
        return src.rsplit("/", 1)[-1]

    def local(self, name: str) -> bool:
        return self.module_of.get(name) is not None

    # links ------------------------------------------------------------------------------------
    def link(self, name: str, page: str) -> str:
        """Link to a class or enum: its section on a module page, or its DCAT-AP+ reference page."""
        if name in self.types or name not in self.classes and name not in self.enums:
            return f"`{name}`"
        mod = self.module_of.get(name)
        if mod is None:
            return f"[{name}](../elements/{name}.md)"
        target = f"#{anchor(name)}" if mod == page else f"{mod}.md#{anchor(name)}"
        return f"[{name}]({target})"

    # slots ------------------------------------------------------------------------------------
    def own_slots(self, cname: str) -> list[tuple[str, bool]]:
        """(slot, narrowed) pairs: slots declared on the class, then inherited slots it narrows."""
        c = self.classes[cname]
        out = [(s, False) for s in c.slots or []]
        names = {s for s, _ in out}
        for s in (c.slot_usage or {}):
            if s not in names:
                out.append((s, True))
        return out

    def is_generic_setting(self, sname: str) -> bool:
        if sname in GENERIC_SLOTS:
            return False
        try:
            return bool(GENERIC_SLOTS & set(self.sv.slot_ancestors(sname)))
        except Exception:  # noqa: BLE001 - unknown slot
            return False

    def declares(self, cname: str, sname: str, prop: str) -> bool:
        slot = self.sv.get_slot(sname)
        if slot is not None and getattr(slot, prop, None):
            return True
        usage = (self.classes[cname].slot_usage or {}).get(sname)
        return bool(usage is not None and getattr(usage, prop, None))

    def cardinality(self, cname: str, sname: str, ind) -> str:
        required = bool(ind.required)
        recommended = bool(ind.recommended) and not required
        if recommended and self.is_generic_setting(sname) and not self.declares(cname, sname, "recommended"):
            # Named settings inherit "recommended" from the generic DCAT-AP+ attribute slots;
            # that flag is not meant for every single setting (see How to extend).
            recommended = False
        base = ("1..*" if ind.multivalued else "1") if required else ("0..*" if ind.multivalued else "0..1")
        return base + (" rec." if recommended else "")

    def has_identifier(self, cname: str) -> bool:
        if cname not in self._ids:
            self._ids[cname] = self.sv.get_identifier_slot(cname) is not None
        return self._ids[cname]

    def range_cell(self, ind, page: str) -> str:
        rng = ind.range or "string"
        cell = self.link(rng, page)
        if rng in self.classes:
            inlined = ind.inlined or ind.inlined_as_list or not self.has_identifier(rng)
            cell += " (inlined)" if inlined else " (ref.)"
        for b in ind.bindings or []:
            if b.range:
                cell += f"<br>values: {self.link(b.range, page)}"
        return cell

    def unit_cell(self, ind) -> str:
        unit = getattr(ind, "unit", None)
        code = getattr(unit, "ucum_code", None) if unit is not None else None
        if code:
            return f"`{code}`"
        return text(annotation(ind, "unit_text") or "")

    def slot_row(self, cname: str, sname: str, narrowed: bool, page: str) -> str:
        ind = self.sv.induced_slot(sname, cname)
        desc = text(ind.description)
        maps = mappings(self.sv.get_slot(sname) or ind)
        if maps:
            desc += f"<br><small>Mappings: {maps}</small>"
        name = f"`{sname}`" + (" *(narrowed)*" if narrowed else "")
        return (f"| {name} | {self.range_cell(ind, page)} | {self.cardinality(cname, sname, ind)} | "
                f"{self.unit_cell(ind)} | {desc} |")

    # reverse indexes --------------------------------------------------------------------------
    def _holders(self) -> dict[str, list[tuple[str, str]]]:
        """For every class: the (slot, class) pairs whose range it is."""
        out = defaultdict(list)
        for cname in self.classes:
            if not self.local(cname):
                continue
            for sname, _ in self.own_slots(cname):
                try:
                    rng = self.sv.induced_slot(sname, cname).range
                except Exception:  # noqa: BLE001
                    continue
                if rng in self.classes and rng != cname and (sname, cname) not in out[rng]:
                    out[rng].append((sname, cname))
        return out

    def _enum_users(self) -> dict[str, list[str]]:
        out = defaultdict(list)
        for sname, slot in self.sv.all_slots().items():
            if slot.range in self.enums:
                out[slot.range].append(f"`{sname}`")
            for b in slot.bindings or []:
                if b.range in self.enums:
                    out[b.range].append(f"`{sname}`")
        for cname, c in self.classes.items():
            for sname, usage in (c.slot_usage or {}).items():
                for b in getattr(usage, "bindings", None) or []:
                    if b.range in self.enums:
                        out[b.range].append(f"`{sname}` of {cname}")
                rng = getattr(usage, "range", None)
                if rng in self.enums and f"`{sname}`" not in out[rng]:
                    out[rng].append(f"`{sname}` of {cname}")
        return out

    def _examples(self) -> dict[str, dict[str, list[str]]]:
        """For every class: example files where it is the root ("own") or occurs inside ("other")."""
        hits = defaultdict(lambda: {"own": [], "other": []})
        for path in sorted(EXAMPLES.glob("*.yaml")):
            raw = path.read_text(encoding="utf-8")
            m = re.search(r"#\s*validate-as:\s*(\w+)", raw)
            root = m.group(1) if m else path.stem.split("-")[0]
            if root not in self.classes:
                continue
            seen: set[str] = set()
            self._walk(yaml.safe_load(raw), root, seen)
            hits[root]["own"].append(path.name)
            for cname in seen - {root}:
                hits[cname]["other"].append(path.name)
        return hits

    def _walk(self, obj, cname: str, seen: set[str]) -> None:
        if isinstance(obj, list):
            for item in obj:
                self._walk(item, cname, seen)
            return
        if not isinstance(obj, dict):
            return
        designator = obj.get("record_type")
        if isinstance(designator, str) and designator in self.classes:
            cname = designator
        seen.add(cname)
        for key, value in obj.items():
            if not isinstance(value, (dict, list)):
                continue
            try:
                rng = self.sv.induced_slot(key, cname).range
            except Exception:  # noqa: BLE001 - not a slot of this class
                continue
            if rng in self.classes:
                self._walk(value, rng, seen)

    # classification ---------------------------------------------------------------------------
    def group(self, cname: str) -> str:
        c = self.classes[cname]
        if cname == "Registry":
            return "registry"
        if c.mixin:
            return "mixins"
        ancestors = set(self.sv.class_ancestors(cname))
        if "Dataset" in ancestors or "Activity" in ancestors:
            return "activities"
        if "Plan" in ancestors:
            return "plans"
        if "QuantitativeAttribute" in ancestors:
            return "values"
        if "Device" in ancestors or "Entity" in ancestors:
            return "things"
        return "parts"

    def kind(self, cname: str) -> str:
        group = self.group(cname)
        if group == "activities":
            return "dataset" if "Dataset" in self.sv.class_ancestors(cname) else "activity"
        return {"plans": "plan", "things": "registry record", "values": "value", "parts": "part of a record",
                "mixins": "mixin", "registry": "container"}[group]

    def ordered(self, names: list[str]) -> list[str]:
        """Parents before their children, otherwise in schema order."""
        inside = set(names)
        out: list[str] = []

        def visit(n: str) -> None:
            out.append(n)
            for child in names:
                if self.classes[child].is_a == n and child not in out:
                    visit(child)

        for n in names:
            if self.classes[n].is_a not in inside and n not in out:
                visit(n)
        return out

    # rendering --------------------------------------------------------------------------------
    def diagram(self, cname: str) -> str:
        c = self.classes[cname]
        rels = []
        for sname, _ in self.own_slots(cname):
            if sname in NOT_DRAWN:
                continue
            ind = self.sv.induced_slot(sname, cname)
            rng = ind.range
            if rng not in self.classes or rng in VALUE_RANGES:
                continue
            mult = '"*"' if ind.multivalued else '"0..1"'
            arrow = "*--" if (ind.inlined or ind.inlined_as_list) else "-->"
            rels.append(f"  {cname} {arrow} {mult} {rng} : {sname}")
        if len(rels) < 2:
            return ""
        lines = ["```mermaid", "classDiagram", "  direction LR"]
        if c.is_a:
            lines.append(f"  {c.is_a} <|-- {cname}")
        for m in c.mixins or []:
            lines.append(f"  {m} <|.. {cname}")
            lines.append(f"  class {m} {{\n    <<mixin>>\n  }}")
        lines += rels
        lines.append("```")
        return "\n".join(lines)

    def example_part(self, cname: str) -> list[str]:
        found = self.examples.get(cname)
        if not found:
            return []
        out = []
        own = found["own"]
        embedded = 0
        for name in own:
            path = EXAMPLES / name
            lines = path.read_text(encoding="utf-8").splitlines()
            body = [l for l in lines if not l.startswith("# validate-as:")]
            if embedded < EMBED_MAX_FILES and len(body) <= EMBED_MAX_LINES:
                embedded += 1
                out += ['<details markdown="1">',
                        f"<summary>Example: <code>{name}</code></summary>", "",
                        f"[`tests/data/valid/{name}`]({REPO_BLOB}tests/data/valid/{name})", "",
                        "```yaml", *body, "```", "", "</details>", ""]
        rest = [n for n in own[embedded:]] + found["other"]
        if rest:
            shown = rest[:OTHER_MAX_FILES]
            more = f" and {len(rest) - len(shown)} more" if len(rest) > len(shown) else ""
            out.append(("Also used in " if embedded else "Used in ")
                       + ", ".join(f"[`{n}`]({REPO_BLOB}tests/data/valid/{n})" for n in shown)
                       + more + ".")
            out.append("")
        return out

    def class_section(self, cname: str, page: str) -> str:
        c = self.classes[cname]
        out = [f"### {cname}", ""]
        meta = []
        if c.is_a:
            meta.append(f"is_a {self.link(c.is_a, page)}")
        if c.mixins:
            meta.append("mixins " + ", ".join(self.link(m, page) for m in c.mixins))
        if c.class_uri:
            meta.append(f"class_uri `{c.class_uri}`")
        meta.append(f"[schema reference](../elements/{cname}.md)")
        out += [" · ".join(meta), ""]
        out += [text(c.description) or "*(no description)*", ""]
        maps = mappings(c)
        if maps:
            out += [f"<small>Mappings: {maps}</small>", ""]
        for comment in c.comments or []:
            out += [f"> {text(comment)}", ""]

        holders = self.holders.get(cname, [])
        if holders:
            out += ["Held by: " + ", ".join(f"`{s}` of {self.link(h, page)}" for s, h in holders) + ".", ""]
        if c.mixin:
            users = self.used_by_mixin.get(cname, [])
            if users:
                out += ["Used by: " + ", ".join(self.link(u, page) for u in users) + ".", ""]
        else:
            if c.is_a and self.local(c.is_a):
                out += [f"Has every slot of {self.link(c.is_a, page)}"
                        + (", and the slots of its mixins." if c.mixins else ".") + "", ""]
            elif c.is_a:
                own = {s for s, _ in self.own_slots(cname)}
                induced = {s.name for s in self.sv.class_induced_slots(cname)}
                inherited = [s for s in INHERITED_SHOWN if s in induced and s not in own]
                if inherited:
                    out += [f"From DCAT-AP+ {self.link(c.is_a, page)}, among others: "
                            + ", ".join(f"`{s}`" for s in inherited) + ".", ""]
            subs = [s for s in self.children.get(cname, []) if self.local(s)]
            if subs:
                out += ["Specialised by: " + ", ".join(self.link(s, page) for s in subs) + ".", ""]

        picture = "" if c.mixin else self.diagram(cname)
        if picture:
            out += [picture, ""]
        rows = [self.slot_row(cname, s, narrowed, page) for s, narrowed in self.own_slots(cname)]
        if rows:
            out += ["| Slot | Range | Card. | Unit | Description |", "|---|---|---|---|---|", *rows, ""]
        out += self.example_part(cname)
        return "\n".join(out)

    def enum_section(self, ename: str, page: str) -> str:
        e = self.enums[ename]
        values = e.permissible_values or {}
        out = [f"### {ename}", ""]
        if e.description:
            out += [text(e.description), ""]
        users = sorted(set(self.enum_users.get(ename, [])))
        if users:
            out += ["Used by: " + ", ".join(users) + ".", ""]
        attribute_types = any(annotation(v, "value_range") for v in values.values())
        if ename == "ChemicalElementEnum":
            table = [", ".join(f"`{v}`" for v in values)]
        elif attribute_types:
            table = ["| Value | Description | Kind | Typical unit | Mappings |", "|---|---|---|---|---|"]
            for name, v in values.items():
                kind = annotation(v, "value_range") or ""
                kind = "qualitative" if "Qualitative" in str(kind) else ("quantity" if kind else "")
                table.append(f"| `{name}` | {text(v.description)} | {kind} | "
                             f"{text(annotation(v, 'typical_unit') or '')} | {mappings(v)} |")
        else:
            with_maps = any(mappings(v) for v in values.values())
            table = ["| Value | Description" + (" | Mappings |" if with_maps else " |"),
                     "|---|---" + ("|---|" if with_maps else "|")]
            for name, v in values.items():
                row = f"| `{name}` | {text(v.description)}"
                table.append(row + (f" | {mappings(v)} |" if with_maps else " |"))
        if len(values) > LONG_ENUM:
            out += ['<details markdown="1">', f"<summary>{len(values)} values</summary>", "", *table, "",
                    "</details>", ""]
        else:
            out += [*table, ""]
        return "\n".join(out)

    def module_reference(self, page: str) -> str:
        names = [n for n in self.classes if self.module_of.get(n) == page]
        enums = [n for n in self.enums if self.module_of.get(n) == page]
        out = [BEGIN, "",
               "<!-- Generated by scripts/gen_module_docs.py from the schema and tests/data/valid/. "
               "Edit the schema, not this block. -->", ""]
        grouped = defaultdict(list)
        for n in names:
            grouped[self.group(n)].append(n)
        out += ["## Classes at a glance", "",
                "| Class | Kind | Description |", "|---|---|---|"]
        for key, title, _ in GROUPS:
            for n in self.ordered(grouped.get(key, [])):
                out.append(f"| {self.link(n, page)} | {self.kind(n)} | "
                           f"{first_sentence(self.classes[n].description)} |")
        out += ["", "**How to read the tables:**",
                "- *Card.* `0..1` = optional, one value; `0..*` = optional, a list; `1` = required; "
                "*rec.* = recommended.",
                "- *Range* (ref.) = give the IRI of a record kept elsewhere (usually the registry); "
                "(inlined) = write the record in place. *values:* names the vocabulary of a term slot.",
                "- *Unit* is the typical unit (UCUM code) as a hint for forms; every value states its own "
                "unit (QUDT) in the record.",
                "- *(narrowed)* marks an inherited slot whose range or cardinality the class restricts.",
                ""]
        for key, title, intro in GROUPS:
            members = self.ordered(grouped.get(key, []))
            if not members:
                continue
            out += [f"## {title}", "", intro, ""]
            for n in members:
                out.append(self.class_section(n, page))
        if enums:
            out += ["## Vocabularies", "",
                    "Enumerations of this module. A slot with an enumeration as range accepts only these "
                    "values. A term slot (range `DefinedTerm`) with *values:* recommends them but stays "
                    "open: give `id` and `title` of the term. Every value of an attribute-type vocabulary "
                    "has the IRI `dp_mse_vocab:<value>`; use it as `type` of a generic attribute.", ""]
            for n in enums:
                out.append(self.enum_section(n, page))
        out.append(END)
        return "\n".join(out)


def update_page(path: Path, block: str, check: bool) -> bool:
    """Replace the generated block of a page. Returns True if the page changed."""
    if path.exists():
        old = path.read_text(encoding="utf-8")
    else:
        old = f"# {path.stem.capitalize()} module\n\n{BEGIN}\n{END}\n"
    if BEGIN not in old or END not in old:
        raise SystemExit(f"{path}: markers {BEGIN!r} / {END!r} not found")
    head, rest = old.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    new = head + block + tail
    if new == old:
        return False
    if not check:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(new, encoding="utf-8", newline="\n")
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only report pages that are out of date")
    args = parser.parse_args()
    ref = Reference(SchemaView(str(SCHEMA)))
    changed = []
    for module in MODULES:
        page = PAGES / f"{module}.md"
        if update_page(page, ref.module_reference(module), args.check):
            changed.append(page.relative_to(ROOT).as_posix())
    if args.check and changed:
        print("out of date: " + ", ".join(changed))
        sys.exit(1)
    print(("would change: " if args.check else "updated: ") + (", ".join(changed) or "nothing"))


if __name__ == "__main__":
    main()
