# dp_MSE

A wall is built by wire arc additive manufacturing, stress-relieved, and cut into specimens. One specimen goes through a tensile test, and the test produces a curve. Months later someone wants to reuse the curve and asks:

- Which wire lot was the wall built from?
- Was the wall stress-relieved before it was cut?
- Did the build use the travel speed of the SOP, or the faster one the group switched to?
- Where in the wall was the specimen taken, and in which direction?

**dp_MSE** is a metadata profile that records exactly these answers, in a form that people can fill in and machines can check and query.

dp_MSE stands for *DCAT-AP+ profile for Material Science and Engineering*. It extends [DCAT-AP+](https://nfdi-de.github.io/dcat-ap-plus/), the provenance extension of the European catalogue standard DCAT-AP. It describes **how a dataset was created**:

- which manufacturing, monitoring, characterization or simulation step produced it;
- on which machine, with which tools and in which configuration;
- following which procedure, and with which settings;
- what it is about: a build, a workpiece, a specimen or a material lot.

The first focus is on process chains of additive manufacturing. These are directed energy deposition (with arc, laser or electron beam, from wire or powder), powder bed fusion and material extrusion. The profile also covers the steps that follow: heat treatment, machining, testing and simulation.

!!! info "Status: version 0.1.0, a first complete draft"
    dp_MSE was built from a catalogue of about 950 terms. The terms were collected from the literature on additive manufacturing, machining, heat treatment, process monitoring and materials testing. The schema was then reviewed by hand.

    - All classes, slots and vocabularies are proposals, open for discussion.
    - The examples are illustrative. The profile has not yet been applied to real datasets.
    - Known limitations are listed on the [About](about.md#known-limitations) page.

---

## What dp_MSE describes

Three kinds of records, linked to each other:

- **Datasets:** what was published.
- **Activities:** what happened.
- **Things:** what was used, made or examined.

```mermaid
flowchart TB
  ds[/"Dataset<br/>tensile curve"/]
  test(["Characterization<br/>tensile test"])
  plan["Procedure (as run)<br/>based on the SOP"]
  spec["Specimen V2"]
  wall["Workpiece<br/>wall, stress-relieved"]
  ht(["ManufacturingProcess<br/>stress relief"])
  build(["DEDDeposition<br/>WAAM build"])
  wire[("Material<br/>wire lot 4711")]
  cell[("Machine<br/>WAAM cell")]

  ds -- was_generated_by --> test
  test -- realized_plan --> plan
  test -- evaluated_entity --> spec
  spec -- derived_from --> wall
  wall -- was_generated_by --> ht
  ht -- used_workpiece --> wallasbuilt["Workpiece<br/>wall, as built"]
  wallasbuilt -- was_generated_by --> build
  build -. used_material .-> wire
  build -. used_machine .-> cell
```

Rounded boxes are activities. Rectangles are things and plans. Cylinders are records kept once in a registry and referenced by their IRI. The [Overview](overview.md) explains the picture step by step.

## The six modules

<div class="grid cards" markdown>

-   **[Core](modules/core.md)**

    ---

    The building blocks every record uses:

    - the recurring description of a process step;
    - templates (standard procedures and configurations);
    - machines, tools, material lots, workpieces and specimens;
    - the `Quantity` value node, with roles, bounds and derivations;
    - the registry.

-   **[Deposition](modules/deposition.md)**

    ---

    Plans and runs of additive deposition:

    - directed energy deposition with arc, laser or electron beam;
    - powder bed fusion;
    - material extrusion.

    Settings come in reusable bundles (path, atmosphere, thermal management, energy source, feedstock). Per-layer and per-region overrides, multi-material feeds and hybrid build schedules are included.

-   **[Processing](modules/processing.md)**

    ---

    The other steps of a process chain:

    - heat treatment, including case hardening and sintering;
    - machining and grinding, with their tools;
    - hot forming, co-extrusion and casting;
    - powder metallurgy and foam production;
    - surface treatment;
    - feedstock and specimen preparation.

-   **[Monitoring](modules/monitoring.md)**

    ---

    Signals recorded while a part is made or used:

    - the monitoring activity and its dataset;
    - sensor configurations with calibration;
    - machine logs and statistical monitoring;
    - data-quality annotations;
    - monitoring in service.

-   **[Characterization](modules/characterization.md)**

    ---

    Tests and measurements on workpieces and specimens:

    - mechanical tests: tensile, hardness, fatigue and tribological;
    - microscopy, diffraction, computed tomography and composition analysis;
    - residual stress, by diffraction, hole drilling and ring-core milling;
    - measurements on hot parts.

-   **[Simulation](modules/simulation.md)**

    ---

    Process and material simulations:

    - simulation procedures and chains of models;
    - model calibration and system identification;
    - the simulation dataset and what it is about.

</div>

## Where to go next

| If you want to … | Read |
|---|---|
| Write and check a first record | [Getting started](getting-started.md) |
| Know whether dp_MSE fits your work | [Intended users](dp-mse-users.md) |
| Understand the model as a whole | [Overview](overview.md), then [Design patterns](design-patterns.md) |
| Look up the fields for your technique | the module pages, e.g. [Deposition](modules/deposition.md) or [Characterization](modules/characterization.md) |
| See complete, validated scenarios | [Working with data](working-with-data/index.md) and the [use cases](working-with-data/use-cases.md) |
| Add a field, a technique or a vocabulary term | [How to extend](how-to-extend.md) |
| See every class, slot and enumeration with all details | [Schema reference](elements/index.md) |

## Built on

- **[DCAT-AP+](https://nfdi-de.github.io/dcat-ap-plus/):** datasets, activities, plans, devices, entities and attributes. dp_MSE adds narrower classes and new slots, and keeps the DCAT-AP+ classes and their RDF identity.
- **[PROV-O](https://www.w3.org/TR/prov-o/):** activities, plans and entities are PROV classes, so the provenance graph can be queried with standard tools.
- **[metadata4ing](https://w3id.org/nfdi4ing/metadata4ing):** its *processing step* pattern. Every step answers the same questions: what kind, when, with what, following which plan, on what.
- **[QUDT](https://qudt.org/):** units and quantity kinds of every number.
- **[PMDco](https://w3id.org/pmd/co) and other ontologies:** linked through mappings (exact, close, broad, related), not used as identifiers. dp_MSE terms therefore stay stable when an ontology changes.

dp_MSE is written in [LinkML](https://linkml.io). JSON Schema, OWL, a JSON-LD context, Python classes and this documentation are all generated from the same YAML files.
