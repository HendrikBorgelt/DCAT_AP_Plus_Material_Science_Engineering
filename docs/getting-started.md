# Getting started

This page walks you through a first record: a Vickers hardness profile on a cross-section of a wall built by wire arc additive manufacturing (WAAM). You write two small YAML files, check them against the schema and convert them to RDF. It takes about fifteen minutes.

You will meet the ideas that every dp_MSE record uses:

- records that are described once and referenced by IRI (the **registry**);
- a dataset, the activity that **generated** it, and what the activity **evaluated**;
- a **template** (the SOP) and a **run node** that states only what was different this time;
- named settings as **quantities** with unit and quantity kind;
- terms from **vocabularies**.

---

## 1. Set up

**Option A: the project repository (recommended).** It contains the schema, the examples and all tools. You need [git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering.git
cd DCAT_AP_Plus_Material_Science_Engineering
uv sync --group dev
```

**Option B: LinkML only.** Install LinkML into an environment with Python 3.11 or later (`pip install linkml`), and copy the folder `src/dp_mse/schema/` from the repository. The schema is split over several files: `dp_mse.yaml` imports the six modules and the pinned copy of DCAT-AP+ in `imports/`. Keep them together.

The commands below use Option A (`uv run …`). With Option B, leave out `uv run` and adjust the schema path.

## 2. Describe what is reused: the registry

The machine, the SOP and the specimen exist before the measurement and are used by more than one dataset. They are described once, in the **registry**, and every dataset references them by IRI. Save this as `registry.yaml`:

```yaml
machines:
  - id: ex:machine/hardness-tester-01
    title: "Vickers hardness tester"
    type: {id: dp_mse_vocab:hardness_testing_machine, title: "hardness testing machine"}
    manufacturer: "PLACEHOLDER"
    located_in: {title: "Materials testing lab"}

procedures:
  - id: ex:sop/hv05-profile-v2
    record_type: HardnessTestProcedure
    title: "Vickers HV0.5 profile along the build direction"
    template_version: "2"
    template_status: active
    hardness_scale: hv
    indenter_type: vickers
    test_force:
      - {value: 4.903, unit: unit:N, has_quantity_type: quantitykind:Force}
    dwell_time:
      - {value: 15, unit: unit:SEC, has_quantity_type: quantitykind:Time}
    indentation_pattern: line_profile
    indent_spacing:
      - {value: 0.5, unit: unit:MilliM, has_quantity_type: quantitykind:Length}

specimens:
  - id: ex:specimen/wall-2026-002-M1
    title: ["Cross-section M1 of wall 2026-002"]
    derived_from: ex:workpiece/wall-2026-002-sr
    extraction_location:
      region_label: "middle of the wall length"
    section_plane: bd_sd
    surface_condition: polished
```

What each part does:

- **`id`** is the IRI of the record. `ex:` stands for `http://example.org/` and is meant for examples only. In real records, use full IRIs of your institution, e.g. `https://data.example-institute.org/machine/hardness-tester-01`.
- **`type`** says what kind of thing this is. It is a *term* with `id` and `title`, here from the dp_MSE device vocabulary ([DeviceKindEnum](modules/core.md#devicekindenum)). Device terms are recommended, not enforced: if your device is missing, use a term of your own and tell us.
- **`record_type: HardnessTestProcedure`** says which kind of procedure this is. The registry list `procedures` accepts every procedure class, so each entry names its own.
- **Named settings** such as `test_force` are lists of quantities: a number (`value`), a unit and a quantity kind from [QUDT](https://qudt.org/). There is a list even for a single value, because all named settings specialise the generic attribute slot of DCAT-AP+, which takes a list.
- **Enumeration values** (`hv`, `vickers`, `line_profile`, `bd_sd`, `polished`) come from closed lists and are written in lower case with underscores. The module pages list all values, e.g. [SectionPlaneEnum](modules/core.md#sectionplaneenum).
- **The specimen** points to the workpiece it was cut from (`derived_from`) and says where and how it was taken. Here the wall had been stress-relieved, so the specimen points to the stress-relieved state of the wall (`…-sr`), which is a record of its own ([why](design-patterns.md#pattern-4-process-chains-and-material-states)).

## 3. Describe the measurement: the dataset

The dataset is what you publish: the hardness values in a file, and this description. Save it as `hardness-dataset.yaml`:

```yaml
id: ex:dataset/wall-2026-002-M1-hardness
title: ["Hardness profile of cross-section M1"]
description: ["Vickers HV0.5 profile from the substrate to the top of wall 2026-002, stress-relieved."]
is_about_entity: [ex:specimen/wall-2026-002-M1]
was_generated_by:
  - id: ex:dataset/wall-2026-002-M1-hardness/test
    record_type: Characterization
    title: ["Vickers hardness profile of M1"]
    started_at_time: "2026-11-20T10:00:00+01:00"
    evaluated_entity: [ex:specimen/wall-2026-002-M1]
    used_machine: [ex:machine/hardness-tester-01]
    realized_plan:
      record_type: HardnessTestProcedure
      id: ex:dataset/wall-2026-002-M1-hardness/test/plan
      title: "Hardness profile as run"
      based_on: ex:sop/hv05-profile-v2
      indent_spacing:
        - {value: 1.0, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
    investigated_property:
      - {id: dp_mse_vocab:vickers_hardness, title: "Vickers hardness"}
```

Read it from top to bottom:

```mermaid
flowchart LR
  ds[/"CharacterizationDataset<br/>hardness profile M1"/]
  act(["Characterization<br/>Vickers hardness profile"])
  run["HardnessTestProcedure (run node)<br/>indent spacing 1.0 mm"]
  sop[("HardnessTestProcedure<br/>SOP HV0.5 profile v2<br/>indent spacing 0.5 mm")]
  spec[("Specimen M1")]
  hv[("Machine<br/>hardness tester")]

  ds -- was_generated_by --> act
  ds -. is_about_entity .-> spec
  act -. evaluated_entity .-> spec
  act -. used_machine .-> hv
  act -- realized_plan --> run
  run -. based_on .-> sop
```

- The **dataset** says what it is about (`is_about_entity`) and which activity generated it (`was_generated_by`).
- The **activity** is written in place, inside the dataset. It is a `Characterization`. It names the specimen it evaluated and the machine it used, both by IRI.
- The **plan** of the activity is a *run node*: it is `based_on` the SOP and states only what differs. This time the indents were 1.0 mm apart instead of 0.5 mm. Everything else (force, dwell time, indenter) still comes from the SOP. [Design pattern 3](design-patterns.md#pattern-3-templates-and-run-nodes) explains how the effective settings are resolved.
- **`investigated_property`** names what was measured. The values themselves are data and belong in the data file, not in the metadata.

## 4. Validate

```bash
uv run linkml-validate -s src/dp_mse/schema/dp_mse.yaml -C Registry registry.yaml
uv run linkml-validate -s src/dp_mse/schema/dp_mse.yaml -C CharacterizationDataset hardness-dataset.yaml
```

`-C` names the class the file is checked against: a registry file is a `Registry`, a dataset record a `CharacterizationDataset`, `ProcessMonitoringDataset` or `SimulationDataset`. Both commands should answer `No issues found`.

A mistake looks like this. Write `section_plane: transverse` instead of `bd_sd`:

```text
[ERROR] [registry.yaml/0] 'transverse' is not one of ['xy', 'yz', 'xz', 'bd_td', 'bd_sd', 'td_sd', 'other'] in /specimens/0/section_plane
```

The message names the value, the allowed values and the path to the field: the first entry of `specimens`, field `section_plane`.

!!! tip "Examples in the repository"
    Every file in `tests/data/valid/` is a validated example. Its first line names the class it validates as (`# validate-as: Workpiece`). The module pages show them next to each class.

## 5. Convert to RDF

Validate first, then convert:

```bash
uv run linkml-convert --no-validate -s src/dp_mse/schema/dp_mse.yaml -C CharacterizationDataset -t ttl -o hardness-dataset.ttl hardness-dataset.yaml
```

!!! note "Why `--no-validate`?"
    `linkml-convert` checks the record again after loading it into Python objects. On the way, LinkML turns some references into nested objects, so the second check fails although the record is valid. `linkml-validate` checks the file as written; once it passes, convert without the second check. See [known limitations](about.md#known-limitations).

An excerpt of the result:

```turtle
ex:dataset\/wall-2026-002-M1-hardness a dcat:Dataset ;
    dcterms:title "Hardness profile of cross-section M1" ;
    dcterms:subject ex:specimen\/wall-2026-002-M1 ;
    prov:wasGeneratedBy ex:dataset\/wall-2026-002-M1-hardness\/test .

ex:dataset\/wall-2026-002-M1-hardness\/test dcterms:title "Vickers hardness profile of M1" ;
    prov:startedAtTime "2026-11-20T10:00:00+01:00"^^xsd:dateTime ;
    prov:used ex:dataset\/wall-2026-002-M1-hardness\/test\/plan , ex:specimen\/wall-2026-002-M1 ;
    prov:wasAssociatedWith ex:machine\/hardness-tester-01 ;
    dp_mse:investigated_property dp_mse_vocab:vickers_hardness ;
    dp_mse:record_type "Characterization" .

ex:dataset\/wall-2026-002-M1-hardness\/test\/plan dcterms:title "Hardness profile as run" ;
    prov:wasDerivedFrom ex:sop\/hv05-profile-v2 ;
    dp_mse:indent_spacing [ a qudt:Quantity ;
        prov:value "1.0"^^xsd:float ;
        qudt:unit unit:MilliM ;
        qudt:hasQuantityKind quantitykind:Length ] .
```

The DCAT-AP+ slots become terms of standard vocabularies:

- `was_generated_by` becomes `prov:wasGeneratedBy`;
- `based_on` becomes `prov:wasDerivedFrom`;
- `is_about_entity` becomes `dcterms:subject`.

Named settings get their own IRI in the dp_MSE namespace (`dp_mse:indent_spacing`). That is how the effective-settings query recognises them.

---

## Rules that catch everyone

| Rule | Right | Wrong |
|---|---|---|
| `title` is a **list** on activities, datasets, materials, workpieces and specimens, and a **single text** on plans, machines, tools and attributes | `title: ["Hardness profile"]` on a dataset; `title: "SOP HV0.5"` on a procedure | `title: "Hardness profile"` on a dataset |
| Every quantity needs `value` and `has_quantity_type`; the unit is a QUDT term | `{value: 1.0, unit: unit:MilliM, has_quantity_type: quantitykind:Length}` | `{value: "1.0 mm"}` |
| Named settings are lists, even with one value | `indent_spacing: [{value: 1.0, …}]` | `indent_spacing: {value: 1.0, …}` |
| Terms are objects with `id` and `title` | `type: {id: dp_mse_vocab:pyrometer, title: "pyrometer"}` | `type: pyrometer` |
| Enumeration values are lower case with underscores | `template_status: active`, `value_role: measured` | `ACTIVE`, `Measured` |
| Records kept elsewhere are referenced by IRI; parts of a record are written in place | `used_machine: [ex:machine/lathe-01]`; `extraction_location: {region_label: …}` | the whole machine record inside every run |
| An entry whose class is narrower than the slot's range names its class | `realized_plan: {record_type: HardnessTestProcedure, …}` | leaving `record_type` out, so the plan is read as a plain `Procedure` |
| A run node states only what differs from its template | `based_on: ex:sop/…` plus the changed settings | copying all settings of the SOP |
| Use full IRIs or the prefixes the schema declares | `https://data.example-institute.org/…`, `ex:` in examples | `myinst:sample-1`: an undeclared prefix stays a string and breaks the IRI in RDF |

## Next steps

- [Overview](overview.md) and [Design patterns](design-patterns.md): how the pieces fit together.
- The module pages, for the fields of your technique, e.g. [Deposition](modules/deposition.md) or [Characterization](modules/characterization.md).
- [Use cases](working-with-data/use-cases.md): three complete process chains with several datasets each.
