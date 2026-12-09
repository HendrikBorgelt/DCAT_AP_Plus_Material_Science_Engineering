# Design patterns

dp_MSE has about 100 classes, but they follow a small number of patterns. Once you know the patterns, every module reads the same way. This page explains each pattern, why it was chosen and how it looks in a record.

## Reading guide

| Pattern | Question it answers | Main classes and slots |
|---|---|---|
| [1. The process step](#pattern-1-the-process-step) | How is any step described? | `ProcessStepMixin`, `realized_plan`, `evaluated_entity` |
| [2. Registry records and parts of records](#pattern-2-registry-records-and-parts-of-records) | What gets an IRI, what is written in place? | `Registry`, `id` |
| [3. Templates and run nodes](#pattern-3-templates-and-run-nodes) | How do SOPs and runs relate? | `TemplateMixin`, `based_on`, `previous_version` |
| [4. Process chains and material states](#pattern-4-process-chains-and-material-states) | How is a part followed through its steps? | `precedes`, `generated_item`, `derived_from` |
| [5. Named settings and generic attributes](#pattern-5-named-settings-and-generic-attributes) | Where does a setting go? | named slots, `has_quantitative_attribute`, attribute types |
| [6. Values](#pattern-6-values) | How is a number recorded? | `Quantity`, `value_role`, `Derivation` |
| [7. Terms and vocabularies](#pattern-7-terms-and-vocabularies) | How are kinds and properties named? | `DefinedTerm`, enumerations, `dp_mse_vocab:` |
| [8. Subclasses in lists](#pattern-8-subclasses-in-lists) | How does a list hold several kinds of records? | `record_type` |
| [9. Setting bundles and overrides inside a plan](#pattern-9-setting-bundles-and-overrides-inside-a-plan) | How do settings change per layer or region? | mixins, `LayerBlock`, `ExposureParameterSet`, `MaterialFeed` |
| [10. Metadata and data](#pattern-10-metadata-and-data) | What belongs in the record, what in the file? | `investigated_property`, `MachineLog`, `ResidualStressResult` |
| [11. Experimental designs](#pattern-11-experimental-designs) | How are the runs of a study linked? | `ExperimentalDesign`, `part_of_design` |

At the end, [In RDF](#in-rdf) shows which standard terms the slots become.

---

## Pattern 1: The process step

Every activity answers the same questions, whatever the technique. A WAAM build, a heat treatment, a tensile test, a cutting-force recording and a simulation are described with the same form. dp_MSE takes this *processing step* pattern from [metadata4ing](https://w3id.org/nfdi4ing/metadata4ing).

```mermaid
flowchart LR
  step(["any activity"])
  kind["what kind?<br/>type"]
  when["when?<br/>started_at_time, ended_at_time"]
  machine["with which machine?<br/>used_machine"]
  tool["with which tools?<br/>used_tool"]
  config["configured how?<br/>uses_configuration"]
  plan["following which plan?<br/>realized_plan"]
  io["on or from what?<br/>used_material, used_workpiece, generated_item,<br/>evaluated_entity, evaluated_activity"]
  order["in which order?<br/>precedes"]

  step --- kind
  step --- when
  step --- machine
  step --- tool
  step --- config
  step --- plan
  step --- io
  step --- order
```

The slots come from the mixin `ProcessStepMixin` (time, order, machine, tools, configuration, machine condition) and from DCAT-AP+ (`realized_plan`, `evaluated_entity`, `evaluated_activity`).

There are two kinds of activities:

- **`ManufacturingProcess`** changes or makes things: deposition, heat treatment, machining, cutting specimens. It uses materials and workpieces and generates workpieces or specimens. In DCAT-AP+ terms it is an *evaluated activity*, because other activities can observe it.
- **Data-generating activities** produce datasets:
    - `ProcessMonitoring` evaluates a manufacturing step (`evaluated_activity`);
    - `ServiceMonitoring` and `Characterization` evaluate a thing (`evaluated_entity`);
    - `Simulation` computes what a step or a material would do.

**There is no activity class per technique.** A heat treatment is a `ManufacturingProcess` whose `realized_plan` is a `HeatTreatmentProcedure`. The plan carries the technique-specific settings, and the activity's `type` term names the process. Only two activities have subclasses: `DEDDeposition` (run-level facts such as deposition time, events and deposition efficiency) and `TensileTest`. This keeps the number of classes small: a new technique needs a procedure class, not also an activity class.

## Pattern 2: Registry records and parts of records

dp_MSE has two kinds of structured records:

| | Registry record | Part of a record |
|---|---|---|
| Has an IRI (`id`) | yes | no |
| Lives | once, in the registry (or in a dataset record that others reference) | inside the record that holds it |
| Is used from elsewhere | by IRI: `used_machine: [ex:machine/lathe-01]` | never |
| Examples | `Machine`, `Tool`, `Material`, `Workpiece`, `Specimen`, procedure templates, `ExperimentalDesign`, `ModelCalibration` | `Quantity`, `LocationInPart`, `LayerBlock`, `MaterialFeed`, `HeatTreatmentSegment`, `ProcessEvent`, `Derivation` |
| In RDF | an IRI node | a blank node |

The reference tables on the module pages mark every slot: *(ref.)* means "give the IRI", *(inlined)* means "write it here".

The **registry** (`Registry`) is a container for shared records: machine pool, tool list, material lots, SOPs, standard configurations, workpieces, specimens, process steps and experimental designs. A project can keep one registry file or several. What matters is that every record has one IRI that all datasets use.

!!! warning "Run settings never go onto shared records"
    A machine is shared by many runs. If a run wrote its settings onto the machine record, the next run would overwrite them or add a second value, and neither run could be reconstructed. Settings of a run go into the run's own plan node (`realized_plan`) or configuration node (`uses_configuration`).

## Pattern 3: Templates and run nodes

Most runs follow an SOP and change a few settings. dp_MSE records exactly that:

- **Templates** are procedures and device configurations in the registry. They carry the mixin `TemplateMixin`: `template_version`, `previous_version`, `template_status` (`draft`, `active`, `retired`) and `document_reference`.
- A template can be **based on** another template, e.g. a group variant on an institute SOP.
- A **run node** is the plan or configuration as it was used in one run. It is written inside the activity, is `based_on` a template, and states **only what differs**.
- The **effective value** of a setting is the value stated closest to the run.

```mermaid
flowchart LR
  sop["<b>Institute SOP v2</b><br/>wire feed 8 m/min<br/>travel 0.4 m/min<br/>oscillation<br/>interpass ≤ 400 °C<br/>40 layers"]
  grp["<b>Group B variant</b><br/>travel 0.5 m/min<br/>bidirectional<br/>fixed dwell 120 s"]
  run["<b>Run waam-2026-002</b><br/>50 layers<br/>CNC program"]
  eff["<b>Effective settings</b><br/>wire feed 8 m/min ← SOP<br/>travel 0.5 m/min ← group<br/>bidirectional ← group<br/>fixed dwell 120 s ← group<br/>50 layers ← run<br/>interpass ≤ 400 °C ← SOP ⚠"]
  run -- based_on --> grp -- based_on --> sop
  run ==> eff
```

In the record, the run node holds only two settings:

```yaml
realized_plan:
  id: ex:run/waam-2026-002/procedure
  title: "Procedure as run for waam-2026-002"
  based_on: ex:sop/waam-er70s6-pulse-v2-groupB
  number_of_layers: 50
  toolpath_program: {id: ex:files/wall_220x6x85_bidir.mpf, title: "CNC program"}
```

**Rules:**

- **A setting stated on a node replaces the same setting of every template further up.** This includes list-valued settings: a list is one setting, and the list closest to the run says which entries apply. When a run changes the speed of one of two wire feeds, the run node lists both feeds ([UC3](working-with-data/use-cases.md#uc3)). An entry of a material-feed list that leaves details out takes them from the entry for the same material further up.
- **Run nodes have their own IRI** (`…/procedure`), so a later dataset can point to exactly this plan.
- **A new version of a template gets a new record** with `previous_version` pointing to the old one. Older runs keep pointing to the version they used, so their records stay correct.
- **The status decides what a form offers:** `active` templates for new runs, `draft` only to their authors, `retired` only for reading old records.

!!! note "Open: removing an inherited setting"
    In the example above, the group variant switched from a temperature-triggered dwell to a fixed dwell time. Yet the SOP's interpass limit of 400 °C is still inherited. dp_MSE has no way yet to say "this setting does not apply any more". The two candidates are an explicit "not applicable" marker on named slots, or rules that tie dependent settings together, such as dwell logic and interpass temperature.

### Resolving effective settings in SPARQL

In RDF, `based_on` becomes `prov:wasDerivedFrom`, and every named setting has its own property in the `dp_mse:` namespace. The effective settings of a run node are then one query:

```sparql
# Effective named settings of a run node: for every setting, the value stated closest to the run.
PREFIX prov:   <http://www.w3.org/ns/prov#>
PREFIX qudt:   <http://qudt.org/schema/qudt/>
PREFIX dp_mse: <https://w3id.org/HendrikBorgelt/dp_MSE/>

SELECT ?setting ?value ?unit ?source
WHERE {
  VALUES ?run_node { <http://example.org/run/tandem-2026-003/procedure> }

  ?run_node prov:wasDerivedFrom* ?source .
  ?source ?setting ?object .
  FILTER (STRSTARTS(STR(?setting), STR(dp_mse:)))
  FILTER (?setting NOT IN (dp_mse:record_type, dp_mse:template_status, dp_mse:template_version,
                           dp_mse:configures))
  OPTIONAL { ?object prov:value ?number . }
  OPTIONAL { ?object qudt:unit ?unit . }
  BIND (COALESCE(?number, ?object) AS ?value)

  # keep only the closest statement: no node between the run and ?source states the setting
  FILTER NOT EXISTS {
    ?run_node prov:wasDerivedFrom* ?closer .
    ?closer prov:wasDerivedFrom+ ?source .
    ?closer ?setting ?other .
  }
}
ORDER BY ?setting
```

Generic attributes ([pattern 5](#pattern-5-named-settings-and-generic-attributes)) all use the same property (`dcterms:relation`). For them, "the same setting" means the same attribute type (`dcterms:type`), or the same title when there is no type:

```sparql
PREFIX prov:    <http://www.w3.org/ns/prov#>
PREFIX dcterms: <http://purl.org/dc/terms/>
PREFIX qudt:    <http://qudt.org/schema/qudt/>

SELECT ?setting ?value ?unit ?source
WHERE {
  VALUES ?run_node { <http://example.org/run/boring-2026-017/procedure> }

  ?run_node prov:wasDerivedFrom* ?source .
  ?source dcterms:relation ?attribute .
  ?attribute prov:value ?value .
  OPTIONAL { ?attribute dcterms:type ?type . }
  OPTIONAL { ?attribute dcterms:title ?title . }
  OPTIONAL { ?attribute qudt:unit ?unit . }
  BIND (COALESCE(?type, ?title) AS ?setting)

  FILTER NOT EXISTS {
    ?run_node prov:wasDerivedFrom* ?closer .
    ?closer prov:wasDerivedFrom+ ?source .
    ?closer dcterms:relation ?other .
    OPTIONAL { ?other dcterms:type ?other_type . }
    OPTIONAL { ?other dcterms:title ?other_title . }
    FILTER (COALESCE(?other_type, ?other_title) = ?setting)
  }
}
ORDER BY ?setting
```

Both queries were run on the RDF of the use cases. The [use cases](working-with-data/use-cases.md) show their results.

## Pattern 4: Process chains and material states

A part goes through several steps. dp_MSE links them in two ways:

- **Steps to things:** a step `used_material` and `used_workpiece`, and it `generated_item` (workpieces or specimens). A thing points back with `was_generated_by`.
- **Steps to steps:** `precedes` orders the steps of a chain, including measurements that happen between manufacturing steps.

```mermaid
flowchart TB
  wire[("Material<br/>wire lot 4711")]
  build(["DEDDeposition"])
  wall["Workpiece<br/>wall, as built"]
  ht(["ManufacturingProcess<br/>stress relief"])
  wallsr["Workpiece<br/>wall, stress-relieved"]
  cut(["ManufacturingProcess<br/>wire EDM cutting"])
  spec["Specimen V2"]

  wire -. used_material .-> build
  build -- generated_item --> wall
  build -- precedes --> ht
  wall -- used_workpiece --> ht
  ht -- generated_item --> wallsr
  wallsr -. derived_from .-> wall
  ht -- precedes --> cut
  wallsr -- used_workpiece --> cut
  cut -- generated_item --> spec
  spec -. derived_from .-> wallsr
```

**A step that changes the material creates a new record.** The stress-relieved wall is a new `Workpiece`, `derived_from` the as-built one. The specimens point to the stress-relieved state. A query for "specimens from heat-treated walls" then works without reading free text.

| New record (new IRI) | Same record (same IRI) |
|---|---|
| heat treatment, machining, surface treatment, repair, further deposition, joining | non-destructive measurements (CT, scanning, weighing), storage, transport |

The cost is one more record per state-changing step. A form can create it automatically when such a step is recorded. `condition_designation` gives each state a readable name, e.g. "as built" or "stress-relieved". A purchased blank without a recorded history points to its material lot with `made_of`.

## Pattern 5: Named settings and generic attributes

A setting can be recorded in two ways:

1. **As a named slot**, e.g. `travel_speed` or `indent_spacing`. A named slot has a description, a typical unit and its own RDF property (`dp_mse:travel_speed`), so forms, validation and queries know it. Named settings whose values are quantities specialise the DCAT-AP+ slot `has_quantitative_attribute`. Text-valued ones specialise `has_qualitative_attribute`. That is why they are lists.
2. **As a generic attribute**, i.e. an entry of `has_quantitative_attribute` or `has_qualitative_attribute`. Its `type` is a term from an **attribute-type vocabulary**, and it carries a readable `title`:

```yaml
has_quantitative_attribute:
  - title: "cutting speed"
    type: {id: dp_mse_vocab:cutting_speed, title: "cutting speed"}
    value: 180
    unit: unit:M-PER-MIN
    has_quantity_type: quantitykind:Speed
```

| Use a named slot when the setting … | Use a generic attribute when the setting … |
|---|---|
| is reported for most runs of the technique | is reported only sometimes, or only for some variants |
| is compared across studies, or used to select data | mainly documents the run |
| is often changed in run nodes | rarely changes |

Each module has an attribute-type vocabulary for settings that did not get a named slot:

- [EquipmentAttributeTypeEnum](modules/core.md#equipmentattributetypeenum) and [MaterialAttributeTypeEnum](modules/core.md#materialattributetypeenum) (core);
- [DepositionAttributeTypeEnum](modules/deposition.md#depositionattributetypeenum);
- [ProcessingAttributeTypeEnum](modules/processing.md#processingattributetypeenum);
- [CharacterizationAttributeTypeEnum](modules/characterization.md#characterizationattributetypeenum).

Every value has the IRI `dp_mse_vocab:<value>`, a description, a typical unit and mappings to ontologies. **Always give the `type` when a matching value exists.** Two generic attributes are then the same setting when their types are equal, whatever their titles say. Without a type, only the title can match them, and "feed" versus "feed rate" breaks the override.

[`Material-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Material-002.yaml) shows both kinds on one powder lot:

- `particle_size_d50` is a named slot;
- D10, D90 and flowability are generic attributes, typed `dp_mse_vocab:particle_size_d10` and so on.

## Pattern 6: Values

Every number in dp_MSE is a `Quantity`:

```yaml
interpass_temperature:
  - value: 100
    lower_bound: 90
    upper_bound: 100
    unit: unit:DEG_C
    has_quantity_type: quantitykind:Temperature
```

| Slot | Meaning |
|---|---|
| `value` (required) | the number |
| `unit` | a QUDT unit, e.g. `unit:MilliM`, `unit:DEG_C`, `unit:M-PER-MIN` |
| `has_quantity_type` (required) | a QUDT quantity kind, e.g. `quantitykind:Length`; it tells a wire feed *speed* from a powder *mass flow* in the same slot |
| `value_role` | `specified` (setpoint; the default when absent), `nominal` (datasheet, certificate or design value), `measured` (copied from a measurement), `derived` (calculated; say how in `derivation`) |
| `lower_bound`, `upper_bound` | a tolerance or a window around the value |
| `reported_value` | the value as written in the source, e.g. "15.2 s/50 g" |
| `uncertainty`, `number_of_values`, `statistic` | for measured values: the spread, how many values, and which statistic (`mean`, `median`, `rms`, `minimum`, `maximum`, `single_value`) |
| `derivation` | for derived values: method, input quantities, assumed constants |

A derived value carries its own recipe:

```yaml
deposition_efficiency:
  - value: 72
    unit: unit:PERCENT
    has_quantity_type: quantitykind:MassFraction
    value_role: derived
    derivation:
      derivation_method: {id: ex:method/mass-balance, title: "deposit mass over delivered powder mass"}
      derivation_input:
        - {title: "deposit mass", value: 412, unit: unit:GM, has_quantity_type: quantitykind:Mass, value_role: measured}
        - {title: "delivered powder mass", value: 572, unit: unit:GM, has_quantity_type: quantitykind:Mass, value_role: derived}
```

!!! note "Units on slots and units in values"
    Each quantity slot names a *typical unit* in the schema, as a UCUM code: `mm`, `Cel`, `m/min`. It is a hint for forms. The unit that counts is the QUDT unit stated in each value.

## Pattern 7: Terms and vocabularies

Kinds of things and processes, measured properties, models and methods are **terms**: objects with an `id` (an IRI) and a `title`. Terms are recorded as DCAT-AP+ `DefinedTerm`.

```yaml
type: {id: dp_mse_vocab:pyrometer, title: "pyrometer"}
investigated_property:
  - {id: dp_mse_vocab:residual_stress, title: "residual stress"}
```

dp_MSE uses two kinds of value lists:

| | Closed enumeration | Open vocabulary (binding) |
|---|---|---|
| Slot range | the enumeration itself, e.g. `template_status: active` | `DefinedTerm`, with a recommended binding to an enumeration |
| Other values | invalid | allowed: use a term of your own with `id` and `title` |
| Used for | small, stable lists: value roles, orientations, segment kinds, test validity | long lists that will grow: device kinds, investigated properties, model kinds |
| Examples | [ValueRoleEnum](modules/core.md#valueroleenum), [SegmentKindEnum](modules/processing.md#segmentkindenum) | [DeviceKindEnum](modules/core.md#devicekindenum), [InvestigatedPropertyEnum](modules/core.md#investigatedpropertyenum), [ModelKindEnum](modules/simulation.md#modelkindenum) |

**dp_MSE gives every vocabulary value its own IRI** in the namespace `dp_mse_vocab:` (`https://w3id.org/HendrikBorgelt/dp_MSE/vocab/`). Ontology terms are attached as **mappings**, never used as the identity:

```yaml
upslope_time:
  description: Time over which the current rises to its process value after ignition.
  meaning: dp_mse_vocab:upslope_time
  close_mappings:
    - hto:HTO_0000008
```

Why not use the ontology terms directly?

- **Stability:** ontologies such as PMDco are still changing. A dp_MSE IRI stays the same when a mapping target is renamed or deprecated. Only the mapping is updated.
- **Precision:** a mapping says *how* close a term is: exact, close, broad, narrow or related. Many settings have only a broader ontology term, e.g. "a temperature" or "a process parameter".
- **One identity per concept:** a slot (`dp_mse:interpass_temperature`) and a vocabulary value (`dp_mse_vocab:…`) never share an IRI.

The mappings are listed next to every class, slot and value on the module pages.

## Pattern 8: Subclasses in lists

Several slots accept a class *and its subclasses*:

| Slot | Range | Holds e.g. |
|---|---|---|
| `realized_plan` of a `ManufacturingProcess` or `Characterization` | `Procedure` | `HeatTreatmentProcedure`, `HardnessTestProcedure`, `DiffractionProcedure` |
| `realized_plan` of a `DEDDeposition` | `DEDProcedure` | `WAAMProcedure`, `LaserDEDProcedure` |
| `procedures` of the registry | `Procedure` | every procedure class |
| `uses_configuration` | `DeviceConfiguration` | `SensorConfiguration` |
| `tools`, `materials` of the registry | `Tool`, `Material` | `CuttingTool`, `Lubricant` |
| `was_generated_by` of a `CharacterizationDataset` | `Characterization` | `TensileTest` |

Such an entry names its class in `record_type`:

```yaml
realized_plan:
  record_type: LaserDEDProcedure
  id: ex:run/ldded-2026-031/procedure
  based_on: ex:sop/ldded-316l-wall-v1
  laser_power:
    - {value: 1800, unit: unit:W, has_quantity_type: quantitykind:Power}
```

The validator then checks the entry against `LaserDEDProcedure`. Without `record_type`, the entry is read as a `DEDProcedure`, and `laser_power` would be rejected. The use-case files also give `record_type` where it repeats the range (e.g. `record_type: Characterization`). This is not required, but it makes the files easier to read.

!!! warning "In RDF, `record_type` is a plain value"
    The converter writes the class of such an entry as a plain value, `dp_mse:record_type "LaserDEDProcedure"`, and often adds no `rdf:type`. Where it adds one, it is the `class_uri` of the class, which many classes share: every procedure class has `prov:Plan`, and machines get `prov:Agent`. To select all laser DED procedures in SPARQL, filter on `dp_mse:record_type`. See [known limitations](about.md#known-limitations).

## Pattern 9: Setting bundles and overrides inside a plan

The deposition processes share many settings. Arc, laser and electron-beam DED all have a travel speed, a layer height, an interpass temperature and a shielding gas. dp_MSE defines each setting once, in a **mixin** (a setting bundle), and lets the procedure classes combine the bundles:

```mermaid
classDiagram
  direction LR
  class DEDProcedure
  class WAAMProcedure
  class LaserDEDProcedure
  class ElectronBeamDEDProcedure
  class DepositionPathSettingsMixin
  <<mixin>> DepositionPathSettingsMixin
  class AtmosphereSettingsMixin
  <<mixin>> AtmosphereSettingsMixin
  class ThermalManagementSettingsMixin
  <<mixin>> ThermalManagementSettingsMixin
  class MultiMaterialDesignMixin
  <<mixin>> MultiMaterialDesignMixin
  class ArcSourceSettingsMixin
  <<mixin>> ArcSourceSettingsMixin
  class LaserSourceSettingsMixin
  <<mixin>> LaserSourceSettingsMixin
  class ElectronBeamSettingsMixin
  <<mixin>> ElectronBeamSettingsMixin
  class WireFeedSettingsMixin
  <<mixin>> WireFeedSettingsMixin
  class PowderFeedSettingsMixin
  <<mixin>> PowderFeedSettingsMixin

  DEDProcedure <|-- WAAMProcedure
  DEDProcedure <|-- LaserDEDProcedure
  DEDProcedure <|-- ElectronBeamDEDProcedure
  DepositionPathSettingsMixin <|.. DEDProcedure
  AtmosphereSettingsMixin <|.. DEDProcedure
  ThermalManagementSettingsMixin <|.. DEDProcedure
  MultiMaterialDesignMixin <|.. DEDProcedure
  ArcSourceSettingsMixin <|.. WAAMProcedure
  WireFeedSettingsMixin <|.. WAAMProcedure
  LaserSourceSettingsMixin <|.. LaserDEDProcedure
  PowderFeedSettingsMixin <|.. LaserDEDProcedure
  WireFeedSettingsMixin <|.. LaserDEDProcedure
  ElectronBeamSettingsMixin <|.. ElectronBeamDEDProcedure
  WireFeedSettingsMixin <|.. ElectronBeamDEDProcedure
```

The same bundles carry the **overrides inside a plan**. These are settings that apply only to some layers or regions:

- **`LayerBlock`**: a range of layers (`first_layer`, `last_layer`) with the settings that differ there. Every DED setting can be stated. A procedure lists its blocks in `layer_schedule`.
- **`ExposureParameterSet`**: the beam settings for one region of a powder bed part (`region_kind`: contour, infill, down-skin, …). A `PBFProcedure` lists them in `exposure_parameter_sets`.
- **`MaterialFeed`**: one feedstock stream: which material lot, through which feeder, at which rate, with which designed share. A procedure lists the feeds in `material_feeds`, and a layer block can change them, e.g. for graded builds.

The rule is the same as for templates: **the closest statement wins.** For layer *n*, a setting comes from the block that contains *n* if the block states it, and from the procedure otherwise. A block's `material_feeds` say which feeds run in its layers. An entry that only names its material, as in the example below, takes the feeding device and the rate from the procedure's entry for the same material. An example from [`LaserDEDProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/LaserDEDProcedure-001.yaml), a wall graded from 316L to Inconel 625:

```yaml
laser_power:
  - {value: 1800, unit: unit:W, has_quantity_type: quantitykind:Power}
layer_schedule:
  - first_layer: 21
    last_layer: 40
    material_feeds:
      - fed_material: ex:material/powder-316l-lot-2026-17
        designed_fraction:
          - {value: 50, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
      - fed_material: ex:material/powder-in625-lot-2026-03
        designed_fraction:
          - {value: 50, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
    laser_power:
      - {value: 1900, unit: unit:W, has_quantity_type: quantitykind:Power}
```

Layers 21 to 40 use both powders at equal shares and 1900 W. All other layers use 1800 W.

## Pattern 10: Metadata and data

dp_MSE describes data; it does not hold it:

- curves, images, volumes, signals and logs stay in files;
- result values (strengths, hardness values, stress values) also stay in files.

The record says what the data means and how it came about:

| Question | Where it is answered |
|---|---|
| What was measured? | `investigated_property` of the activity, from [InvestigatedPropertyEnum](modules/core.md#investigatedpropertyenum) |
| Which signals does the machine log contain, and how are they indexed? | `MachineLog`: `log_source`, `logged_variable`, `log_index`, `log_file` |
| How were several signal sources aligned in time and space? | `time_synchronisation`, `spatial_registration_method` of `ProcessMonitoring` |
| Where are gaps or faults in the data? | `data_quality_annotations` (`ProcessEvent`: when, at which layer, what) |
| What is a reported residual stress an average of? | `ResidualStressResult`: stress kind, component, information depth, prior loading |
| How was a value derived? | `derivation` of the `Quantity` |

A few figures may be copied into the record as quantities with `value_role: measured`, e.g. a mean current from the machine log or the measured density used to select samples. The full results stay in the dataset's files.

## Pattern 11: Experimental designs

A parameter study is a set of runs that belong together. dp_MSE records the design once, as a registry record, and lets every run point to it:

```yaml
# the design (registry)
id: ex:doe/ldded-316l-power-speed
title: "Laser power and travel speed screening, 316L walls"
design_type: full_factorial
design_factors:
  - factor_setting: laser_power
    factor_levels:
      - {value: 1400, unit: unit:W, has_quantity_type: quantitykind:Power}
      - {value: 1800, unit: unit:W, has_quantity_type: quantitykind:Power}
  - factor_setting: travel_speed
    factor_levels:
      - {value: 8, unit: unit:MilliM-PER-SEC, has_quantity_type: quantitykind:Speed}
      - {value: 12, unit: unit:MilliM-PER-SEC, has_quantity_type: quantitykind:Speed}
design_responses:
  - {id: dp_mse_vocab:relative_density, title: "relative density"}
```

```yaml
# one run of the design
id: ex:run/ldded-2026-031
part_of_design: ex:doe/ldded-316l-power-speed
design_point: "P2-V1"
realized_plan:
  record_type: LaserDEDProcedure
  based_on: ex:sop/ldded-316l-wall-v1
  laser_power:
    - {value: 1800, unit: unit:W, has_quantity_type: quantitykind:Power}
  travel_speed:
    - {value: 8, unit: unit:MilliM-PER-SEC, has_quantity_type: quantitykind:Speed}
```

`factor_setting` names the slot that is varied, so the factor values of each run can be read from its run node. We recommend that the run node states every factor, even when its value equals the SOP's. The design point then stays readable without resolving the template chain.

---

## In RDF

The slots map to standard vocabularies wherever DCAT-AP+ does. dp_MSE's own slots get IRIs in `dp_mse:`.

| Slot | RDF property |
|---|---|
| `title`, `description`, `type` | `dcterms:title`, `dcterms:description`, `dcterms:type` |
| `title` of a term (`DefinedTerm`) | `schema:name` |
| `was_generated_by`, `generated_item` | `prov:wasGeneratedBy`, `prov:generated` |
| `realized_plan`, `evaluated_entity`, `used_material`, `used_workpiece` | `prov:used` |
| `evaluated_activity` | `prov:wasInformedBy` |
| `used_machine`, `used_tool` | `prov:wasAssociatedWith` |
| `based_on`, `derived_from` | `prov:wasDerivedFrom` |
| `previous_version` | `prov:wasRevisionOf` |
| `started_at_time` | `prov:startedAtTime` |
| `is_about_entity`, `is_about_activity` | `dcterms:subject` |
| `has_part`, `part_of` | `dcterms:hasPart`, `dcterms:isPartOf` |
| `has_quantitative_attribute`, `has_qualitative_attribute` (generic) | `dcterms:relation` |
| `value`, `unit`, `has_quantity_type` | `prov:value`, `qudt:unit`, `qudt:hasQuantityKind` |
| named settings, `precedes`, `uses_configuration`, `configures`, `made_of`, `record_type`, `investigated_property`, … | `dp_mse:<slot name>` |

Several slots share one PROV property, e.g. `realized_plan` and `evaluated_entity` both become `prov:used`. Queries tell them apart by the class of the object, or by the dp_MSE slot where there is one.
