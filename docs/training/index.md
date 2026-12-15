# Training

The training pages let you build dp_MSE records yourself, in a graph, one small part of the profile at a time. Each exercise uses a **limited pattern**: only the few classes and slots the exercise is about are offered, so you can concentrate on how they fit together. The full profile has about 150 classes; an exercise has four to six.

The workspace is the one of the [schema graph editor](https://hendrikborgelt.github.io/React_flow_test/), adapted for training.

## Exercises

Start with exercise 1. Most of a record is not new: the machine, the wire lot and the SOP of a run are described once, in the registry, and every later record only points to them. The exercises show this: what you write once can be picked later, and what you pick comes with everything it says.

| | Exercise | Module | What you practise |
|---|---|---|---|
| 1 | [Registry records](core-registry.md) | Core | records with an IRI, parts written in place, `has_part` by IRI ([pattern 2](../design-patterns.md#pattern-2-registry-records-and-parts-of-records)) |
| 2 | [A WAAM build](deposition-waam-build.md) | Deposition | the process step, picking what exists, the plan as run and the SOP it is based on ([patterns 1](../design-patterns.md#pattern-1-the-process-step) and [3](../design-patterns.md#pattern-3-templates-and-run-nodes)) |
| 3 | [A heat-treatment SOP](processing-heat-treatment-sop.md) | Processing | a template, a procedure as an ordered list of segments ([pattern 3](../design-patterns.md#pattern-3-templates-and-run-nodes)) |
| 4 | [A heat treatment](processing-heat-treatment.md) | Processing | a run that follows an SOP without repeating it, a new material state ([pattern 4](../design-patterns.md#pattern-4-process-chains-and-material-states)) |
| 5 | [Monitoring a build](monitoring-build-signals.md) | Monitoring | a dataset about an activity, a configuration that changes one setting |
| 6 | [A tensile test](characterization-tensile-test.md) | Characterization | a dataset about a specimen, a subclass in a list (`record_type`) |
| 7 | [A simulation](simulation-distortion.md) | Simulation | a model as run that changes one setting of its template ([pattern 10](../design-patterns.md#pattern-10-metadata-and-data)) |

## How the workspace works

- **Nodes are records** (or parts of records). The header names the class; below it are the fields that matter now: the required ones (marked `*`), the ones the exercise starts with, and every field that has a value.
- **The IRI** of a record is not typed. A new node is **auto**: its IRI is generated, as your software would do. Parts written in place get the IRI of their record plus a suffix (`…/plan`), or none. Open the IRI field to **pick a record that already exists** instead: from the registry, or one you made in another exercise. It comes onto the canvas read-only, with the parts it already has (the segments of an SOP, for example).
- **The type of a node** is chosen at its top, where there is one, and the fields below follow it. A holding segment of a heat treatment shows a temperature and a time, a cooling segment also a medium. A `DEDProcedure` becomes a `WAAMProcedure`, with the fields that only this class has.
- **Terms and units** are picked from lists. `type` and the other term slots list the terms in use for the class; **＋ New term** lets you give an IRI and a label of your own. A quantity starts with the typical unit that the profile states for the slot, and only units of the same quantity kind are offered.
- **Values that cannot be right** are marked in red and counted at the bottom of the canvas: a field that does not go with the type, a wrong unit, a temperature below absolute zero, or two values with the same role.
- **+ add field** at the bottom of a node lists the other slots of the class that the exercise offers. Recommended slots come first. A field you added can be taken away again with its `×`.
- **Link rows** (the rows with a dot on the right) connect records. Click a row: a box opens with what fits: the nodes on the canvas, the records that exist (for links by IRI), and the classes for a new record. Or drag the dot onto a node.
    - A **solid link** is written in place: the target is a part of this record, such as the procedure as run.
    - A **dashed link** is a reference by IRI: the target is a record of its own, usually in the registry. Only its IRI is written.
- **The side panel** has three tabs: the task with a live checklist, the classes of the exercise, and the **record** that your graph stands for, as YAML. Watch the record tab while you build to see how links turn into nested objects or IRIs.
- **Show example** loads an example solution; your own graph is kept, and **Back to my graph** brings it back. Your graph is also kept in your browser when you leave the page, and its records can be picked in the other exercises.
- **Focus mode** gives the workspace the whole window below the header. **☰ Site** opens the site navigation over it; **Escape** closes the navigation, then focus mode.

!!! note "The registry is simulated"
    The records that "already exist" come from the example registries in `tests/data/valid/` and from [`docs/training/registry.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/docs/training/registry.yaml); the term and unit lists come from the example records and [`docs/training/vocabulary.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/docs/training/vocabulary.yaml). The IRIs (`ex:…`) and values are invented, following the [use cases](../working-with-data/use-cases.md). The checklist only looks at classes, links and filled fields: any value that fits is fine.

!!! note "Stricter than the profile"
    The fields per type ([`docs/training/choices.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/docs/training/choices.yaml)) and the marks on values are part of the workspace, not of the schema. The profile states a typical unit per slot as a hint, and leaves all fields of a class open; a validator accepts a holding segment with a cooling medium.
