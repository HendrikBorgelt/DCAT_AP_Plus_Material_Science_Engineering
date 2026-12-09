# Working with data

This page shows how dp_MSE records are kept in files, how they are checked and converted to RDF, and how they can be queried. All commands assume the repository root as working directory and the development environment from [Getting started](../getting-started.md).

## How records are organised

dp_MSE records live in two kinds of files:

| File | Top-level class | Holds |
|---|---|---|
| **Registry file** | `Registry` | records that several datasets use: machines, tools, standard configurations, material lots, procedure templates, workpieces, specimens, process steps, experimental designs, model calibrations |
| **Dataset record** | `CharacterizationDataset`, `ProcessMonitoringDataset`, `SimulationDataset` | one dataset, with the activity that generated it written in place |

A dataset record points to registry records by IRI, e.g. `is_about_entity: [ex:specimen/wall-2026-002-H1]`. Registry records also point to each other, e.g. a workpiece to the step that generated it. A project can split its registry over several files, as long as every record has one IRI that all files use. One possible layout:

```text
records/
  registry/
    lab-equipment.yaml        # machine pool, tools, standard configurations
    lab-sops.yaml             # procedure templates
    project-a.yaml            # material lots, workpieces, specimens, process steps, designs
  datasets/
    waam-2026-002-monitoring.yaml
    wall-2026-002-sr-ct.yaml
    wall-2026-002-H1-tensile.yaml
```

!!! tip "Your own IRIs"
    The examples use the prefix `ex:` (`http://example.org/`). For real records, use a namespace your institution controls, and write full IRIs: `id: https://data.example-institute.org/machine/lathe-01`. A prefix of your own only works once it is declared in the schema ([How to extend](../how-to-extend.md#declaring-your-own-prefix)).

## The example collection

`tests/data/valid/` holds one or more examples per class. They are the test data of the schema, so every example is checked on every change. The class of an example is the part of its file name before the first `-`.

| Module | Example | What it shows |
|---|---|---|
| core | [`Registry-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml) | a registry: machine pool, tool list, material lots, templates, workpieces and process steps |
| | [`Machine-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Machine-001.yaml), [`Tool-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Tool-001.yaml) | a machine-pool entry; a consumable insert on a boring bar |
| | [`Material-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Material-001.yaml), [`Material-002`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Material-002.yaml) | a lot with its certificate; a powder lot with a chemical composition and typed generic attributes |
| | [`Workpiece-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Workpiece-001.yaml), [`Workpiece-002`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Workpiece-002.yaml) | a heat-treated state derived from the as-built one; a hybrid shaft with coordinate frame, joining zone and integrated sensor |
| | [`Specimen-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Specimen-001.yaml), [`LocationInPart-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/LocationInPart-001.yaml) | a tensile specimen with where and how it was taken; a location in a part |
| | [`Quantity-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Quantity-001.yaml) | a target value with a tolerance window |
| | [`Procedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Procedure-001.yaml), [`DeviceConfiguration-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DeviceConfiguration-001.yaml) | a generic procedure template; a run configuration that changes one setting of a standard set-up |
| | [`ManufacturingProcess-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ManufacturingProcess-001.yaml) | a heat-treatment step that generates a new workpiece state |
| | [`ExperimentalDesign-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ExperimentalDesign-001.yaml) | a parameter study that runs point to |
| deposition | [`WAAMProcedure-002`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/WAAMProcedure-002.yaml), [`WAAMProcedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/WAAMProcedure-001.yaml) | a full WAAM SOP; a run node that states only what differs |
| | [`LaserDEDProcedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/LaserDEDProcedure-001.yaml) | a graded wall from 316L to Inconel 625: two material feeds and a layer schedule |
| | [`PBFProcedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/PBFProcedure-001.yaml) | beam settings per region of a powder bed part, support structures |
| | [`DEDDeposition-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-001.yaml), [`DEDDeposition-002`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-002.yaml) | a WAAM build; a run of a parameter study with events and a derived deposition efficiency |
| processing | [`HeatTreatmentProcedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/HeatTreatmentProcedure-001.yaml) | solution annealing and ageing of 17-4PH as an ordered list of segments |
| | [`MachiningProcedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/MachiningProcedure-001.yaml) | face milling with typed cutting parameters and fixturing |
| monitoring | [`SensorConfiguration-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/SensorConfiguration-001.yaml) | the standard set-up of a two-colour pyrometer, with calibration |
| | [`ProcessMonitoring-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoring-001.yaml), [`ProcessMonitoring-002`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoring-002.yaml) | a recording that names its signals; a powder bed build with machine log, statistical monitoring and data-quality annotations |
| | [`ProcessMonitoringDataset-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoringDataset-001.yaml) | the dataset recorded while a wall was built |
| characterization | [`TensileTestProcedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/TensileTestProcedure-001.yaml), [`TensileTest-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/TensileTest-001.yaml) | a test SOP; a test that deviates from it in one setting |
| | [`HardnessTestProcedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/HardnessTestProcedure-001.yaml), [`Characterization-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Characterization-001.yaml) | a hardness SOP as a named procedure (version 2); a hardness profile with a generic procedure |
| | [`TribologicalTestProcedure-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/TribologicalTestProcedure-001.yaml) | a twin-disc test with a running-in stage and a referenced lubricant |
| | [`CharacterizationDataset-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-001.yaml), [`CharacterizationDataset-002`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-002.yaml) | a tensile dataset whose SOP was used unchanged; residual stress by X-ray diffraction |
| simulation | [`SimulationDataset-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/SimulationDataset-001.yaml) | a thermomechanical simulation of a WAAM wall, coupled to a thermal model |
| | [`ModelCalibration-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ModelCalibration-001.yaml) | a heat-source model fitted to experiments |

The files with `uc` in their name belong to the three [use cases](use-cases.md), which combine several records into complete scenarios.

`tests/data/invalid/` holds counter-examples that must fail. For example, [`Quantity-002`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/invalid/Quantity-002.yaml) writes a value role in capitals.

## Validating records

`linkml-validate` checks a file against the schema. `-C` names the class of the file's top-level object:

```bash
linkml-validate -s src/dp_mse/schema/dp_mse.yaml -C Registry records/registry/project-a.yaml
linkml-validate -s src/dp_mse/schema/dp_mse.yaml -C CharacterizationDataset records/datasets/wall-2026-002-sr-ct.yaml
```

The validator checks:

- required slots and cardinalities;
- ranges and closed enumerations;
- `record_type`: an entry is checked against the class it names.

It does not check whether the record that a reference points to exists: that record may sit in another file.

In this repository, `just test` validates every example in `tests/data/valid/` against the class in its file name, and checks that every counter-example in `tests/data/invalid/` fails.

## Converting to RDF

`linkml-convert` writes a record as RDF, e.g. as Turtle:

```bash
linkml-convert --no-validate -s src/dp_mse/schema/dp_mse.yaml -C Registry \
  -t ttl records/registry/project-a.yaml -o project-a.ttl
```

!!! note "Validate first, then convert with `--no-validate`"
    The converter's built-in validation rejects valid records at the moment: it sees a reference as an object. Validate with `linkml-validate`, then convert with `--no-validate`. See [known limitations](../about.md#known-limitations).

In the RDF:

- registry records and run nodes are nodes with their IRI;
- parts of records (quantities, layer blocks, locations) are blank nodes;
- slots become PROV, DCAT or Dublin Core properties where DCAT-AP+ maps them, and `dp_mse:` properties otherwise ([In RDF](../design-patterns.md#in-rdf)).

Records point to each other across files, so **load all files into one graph** before querying. Templates, for example, often sit in a different file than the runs that use them. With Python and rdflib:

```python
from rdflib import Graph

graph = Graph()
for name in ["registry-001.ttl", "uc1-registry.ttl", "uc1-ct.ttl", "uc1-tensile-H1.ttl"]:
    graph.parse(name)

query = open("effective_settings.rq", encoding="utf-8").read()
for row in graph.query(query):
    print(*row)
```

## Querying

The queries below were run on the RDF of [`Registry-001`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml) and the use-case records. The results are shown below each query.

### Effective settings of a run

Which value of each setting applied in a run, and where does it come from? Two queries answer this, one for named settings and one for generic attributes. Both are explained in [pattern 3](../design-patterns.md#resolving-effective-settings-in-sparql). The [use cases](use-cases.md) show their results for every run node.

### All datasets about a part

Datasets point to what they are about. A part's later states and the specimens cut from it point back with `derived_from`. A property path (`*`: any number of steps) follows the whole chain:

```sparql
PREFIX prov:    <http://www.w3.org/ns/prov#>
PREFIX dcterms: <http://purl.org/dc/terms/>

SELECT DISTINCT ?dataset ?title ?subject
WHERE {
  VALUES ?wall { <http://example.org/workpiece/wall-2026-002> }
  {
    ?subject prov:wasDerivedFrom* ?wall .   # the wall, its later states, specimens cut from them
  } UNION {
    ?wall prov:wasGeneratedBy ?subject .    # the run that built the wall
  }
  ?dataset dcterms:subject ?subject .
  OPTIONAL { ?dataset dcterms:title ?title . }
}
ORDER BY ?dataset
```

| Dataset | Title | About |
|---|---|---|
| `ex:dataset/waam-2026-002-monitoring` | Process monitoring of WAAM wall 2026-002 | `ex:run/waam-2026-002` |
| `ex:dataset/wall-2026-002-H1-tensile` | Tensile test of specimen H1 from wall 2026-002 | `ex:specimen/wall-2026-002-H1` |
| `ex:dataset/wall-2026-002-M1-hardness` | Hardness profile of cross-section M1 | `ex:specimen/wall-2026-002-M1` |
| `ex:dataset/wall-2026-002-sr-ct` | CT of wall 2026-002 after stress relief | `ex:workpiece/wall-2026-002-sr` |

Four datasets about three different things are found from the IRI of the as-built wall alone.

### The history of a specimen

The same path, read the other way, gives the steps a specimen went through:

```sparql
PREFIX prov:    <http://www.w3.org/ns/prov#>
PREFIX dcterms: <http://purl.org/dc/terms/>
PREFIX schema:  <http://schema.org/>

SELECT ?state ?step ?step_type ?started
WHERE {
  VALUES ?specimen { <http://example.org/specimen/wall-2026-002-H1> }
  ?specimen prov:wasDerivedFrom* ?state .   # the specimen and every state it was cut or made from
  ?state prov:wasGeneratedBy ?step .
  OPTIONAL { ?step dcterms:type ?type . ?type schema:name ?step_type . }
  OPTIONAL { ?step prov:startedAtTime ?started . }
}
ORDER BY ?started
```

| State | Generated by | Step type | Started |
|---|---|---|---|
| `ex:workpiece/wall-2026-002` | `ex:run/waam-2026-002` | GMAW-based wire arc additive manufacturing | 2026-11-04 08:40 |
| `ex:workpiece/wall-2026-002-sr` | `ex:run/heat-treatment-2026-002` | stress-relief annealing | 2026-11-05 08:00 |
| `ex:specimen/wall-2026-002-H1` | `ex:run/cutting-2026-002` | wire EDM cutting | 2026-11-09 08:30 |

Term titles are `schema:name` in RDF, and other titles are `dcterms:title`.
