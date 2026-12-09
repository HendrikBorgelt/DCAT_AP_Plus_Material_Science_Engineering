# Intended users

dp_MSE is for everyone who produces, keeps or reuses data along a manufacturing process chain in materials science and engineering. It was started for the data of a collaborative research centre (CRC). That data spans additive manufacturing, further processing, monitoring, testing and simulation of the same parts. Nothing in the profile is specific to that centre.

The profile asks for what is needed to understand and reuse a dataset, and no more. Most fields are optional. The few required ones are identifiers, titles and the value and quantity kind of each number. A form can offer a field for every setting the literature reports, but only what is known is filled in.

---

## Who is dp_MSE for?

### Researchers who make parts

You build walls, blocks or components by directed energy deposition, powder bed fusion or material extrusion. You also heat-treat, machine, form, cast or coat them.

dp_MSE gives you:

- **Plans for your process:** `WAAMProcedure`, `LaserDEDProcedure`, `PBFProcedure`, `HeatTreatmentProcedure`, `MachiningProcedure` and others, with named settings taken from the literature.
- **Templates:** your SOP is written once, and a run states only what was different. The form copies the SOP; you change two fields.
- **A record per material state:** as built, stress-relieved, machined. A specimen always points to the state it was cut from.

Start with the [Deposition](modules/deposition.md) and [Processing](modules/processing.md) pages.

### Researchers who monitor processes

You record temperatures, currents, images or scans while a part is built, or in service. dp_MSE describes:

- the sensor set-up and its calibration (`SensorConfiguration`);
- which run the recording belongs to (`evaluated_activity`);
- how signals were synchronised and registered in space;
- the machine's own logs;
- statistical monitoring and its alarms;
- gaps and faults in the data.

The signals themselves stay in your files. See [Monitoring](modules/monitoring.md).

### Researchers who test and measure

You run tensile, hardness, fatigue or wear tests, look at microstructures, scan parts by CT or measure residual stress.

- Each technique has its procedure, with the settings that decide whether two results can be compared.
- The test points to the specimen or workpiece it evaluated. Through it, the test reaches the whole process chain: which build, which heat treatment, where in the part.

See [Characterization](modules/characterization.md).

### Researchers who simulate

You simulate deposition, heat treatment or machining, calibrate heat-source models, or identify process models for control.

- A `SimulationDataset` says whether it is about a manufacturing step or about a material or part.
- Its `SimulationProcedure` names the model kind, software, discretisation and boundary conditions.
- Calibrations are records of their own, referenced by every simulation that uses their parameters.

See [Simulation](modules/simulation.md).

### Data stewards and infrastructure teams

You run the repository, the catalogue or the knowledge graph.

- dp_MSE records are DCAT-AP datasets with PROV provenance, so catalogues that understand DCAT can harvest them.
- The registry gives every machine, material lot, SOP and workpiece one IRI.
- Records convert to RDF, and settings can be resolved with SPARQL ([Working with data](working-with-data/index.md)).

### Developers of forms, ELNs and parsers

You build the tools that fill in the records. dp_MSE is written in LinkML, so you get generated artefacts:

- JSON Schema;
- Python (dataclasses and Pydantic) classes;
- an OWL ontology;
- a JSON-LD context.

The schema also gives you:

- typical units on every quantity slot, as hints for input fields;
- vocabularies with an IRI per value;
- a `record_type` field wherever a list holds several kinds of records;
- the template mechanism, which decides what a form pre-fills.

[How to extend](how-to-extend.md) explains the conventions.

---

## How different groups use dp_MSE

| Group | Typically writes | Typically reads | Main pages |
|---|---|---|---|
| Making parts | runs (`DEDDeposition`, `ManufacturingProcess`) with run nodes; workpieces | SOPs, machine pool, material lots | [Deposition](modules/deposition.md), [Processing](modules/processing.md), [Core](modules/core.md) |
| Monitoring | `ProcessMonitoringDataset` with sensor configurations | the run being monitored | [Monitoring](modules/monitoring.md) |
| Testing and measuring | `CharacterizationDataset` with test procedures; specimens | workpieces, specimens, the process chain | [Characterization](modules/characterization.md) |
| Simulating | `SimulationDataset`, `ModelCalibration` | runs, materials, measured data for calibration | [Simulation](modules/simulation.md) |
| Data stewards | registry entries (machines, lots, SOPs) | everything, as RDF | [Overview](overview.md), [Working with data](working-with-data/index.md) |
| Developers | forms, converters | schema, vocabularies, examples | [How to extend](how-to-extend.md), [Schema reference](elements/index.md) |

## What dp_MSE is not

- **Not a data format.** Curves, images, volumes and logs stay in their files. dp_MSE describes them and links to them.
- **Not an ontology of materials science.** It is an application profile: a schema for records. It reuses ontologies through mappings (PMDco, QUDT, PROV) instead of defining every concept anew.
- **Not a laboratory inventory system.** The registry holds what datasets need to reference. It does not track stock, bookings or maintenance.
- **Not complete.** It covers what the term catalogue found in the literature of its first application area. Other techniques can be added in the same way ([How to extend](how-to-extend.md)).
