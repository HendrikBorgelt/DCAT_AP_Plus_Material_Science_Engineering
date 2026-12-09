# Core module

The core holds what every other module builds on:

- the **process step** and the **templates**: how any activity is described, and how SOPs and standard configurations are reused;
- the **registry records**: machines and tools, material lots, workpieces and specimens;
- the **value node** `Quantity`, with roles, bounds and derivations;
- smaller **parts of records**: locations in a part, chemical compositions, events, coordinate frames, joining zones, cellular architectures;
- **experimental designs** and **calibration**;
- the vocabularies that all modules use: device kinds and investigated properties.

Schema file: `src/dp_mse/schema/dp_mse_core.yaml`. Every other module imports it.

## The core in one picture

```mermaid
classDiagram
  direction LR
  class ManufacturingProcess
  class Procedure
  class DeviceConfiguration
  class Machine
  class Tool
  class Material
  class Workpiece
  class Specimen
  class LocationInPart
  class Quantity
  class ExperimentalDesign

  ManufacturingProcess *-- Procedure : realized_plan
  ManufacturingProcess *-- DeviceConfiguration : uses_configuration
  ManufacturingProcess --> Machine : used_machine
  ManufacturingProcess --> Tool : used_tool
  ManufacturingProcess --> Material : used_material
  ManufacturingProcess --> Workpiece : used_workpiece
  ManufacturingProcess --> Workpiece : generated_item
  ManufacturingProcess --> ExperimentalDesign : part_of_design
  Procedure --> Procedure : based_on
  DeviceConfiguration --> Machine : configures
  Machine --> DeviceConfiguration : standard_configuration
  Tool --> Machine : part_of
  Workpiece --> Workpiece : derived_from
  Workpiece --> Material : made_of
  Specimen --> Workpiece : derived_from
  Specimen *-- LocationInPart : extraction_location
  Material *-- Quantity : settings and properties
```

Filled diamonds (`*--`) are parts written in place; plain arrows are references by IRI.

## Machines, tools and their set-ups

`Machine` and `Tool` are entries of the machine pool and the tool list. They share the slots of `EquipmentMixin`:

- `manufacturer`, `model_name`, `serial_number`;
- `located_in`: the lab or hall;
- `capable_of`: the processes the device can run, as terms;
- `standard_configuration`: its default set-up.

Their `type` comes from [DeviceKindEnum](#devicekindenum), about 70 device kinds from DED machines to hole-drilling devices. Devices are composed with `has_part` and `part_of`: a WAAM cell has a power source, a motion system and a pyrometer as parts, and a torch is part of the cell. A tool can be `is_consumable` (contact tips, inserts).

A device's **set-up** for a run is not part of the device record. It is a `DeviceConfiguration` that `configures` the device ([pattern 2](../design-patterns.md#pattern-2-registry-records-and-parts-of-records)). Sensors have a narrower kind of configuration with calibration data: `SensorConfiguration`, in the [monitoring module](monitoring.md).

`IntegratedSensor` describes a sensor that was built *into* a workpiece and stays there. It records:

- how and when it was integrated (`integration_route`, `integrated_during`);
- where it sits (`sensor_location`);
- its characteristics before and after integration;
- its calibration, through `CalibrationMixin`.

## Materials

A `Material` record is a **lot**: what was delivered or produced, with `lot_number`, `supplier`, `certificate` and `material_designation`. Its `feedstock_form` says whether it is wire, powder, strip, sheet, plate, bar or an insert. The form-specific properties follow:

- `wire_diameter` for wire;
- particle size, morphology, production route, reuse count and virgin fraction for powder.

The **chemical composition** is a list of `ChemicalComposition` entries, one per element or compound. Each entry gives the fraction, the basis (mass or mole fraction), a qualifier and the source:

```yaml
chemical_composition:
  - element: Cr
    fraction:
      - {value: 17.4, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
    composition_basis: mass_fraction
    composition_source: certificate
  - element: C
    fraction:
      - {value: 0.03, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
    composition_basis: mass_fraction
    fraction_qualifier: maximum
    composition_source: specification
  - element: Fe
    composition_basis: mass_fraction
    fraction_qualifier: balance
    composition_source: certificate
```

The qualifier says whether a fraction is the value itself, an upper limit (`maximum`) or the remainder (`balance`). The source says where it comes from: a certificate, a specification or an own analysis.

`Lubricant` is a `Material` with lubricant data (designation, viscosity grade, base oil, viscosity, density). Tribological tests reference it.

## Workpieces and specimens

A **`Workpiece`** is a part in one material state ([pattern 4](../design-patterns.md#pattern-4-process-chains-and-material-states)). Besides its history (`was_generated_by`, `derived_from`, `made_of`), it can carry:

- `condition_designation`: a readable name of the state, e.g. "as built";
- `material_origin`: additive, wrought or cast; hybrid parts combine several;
- `workpiece_frame`: its coordinate frame, i.e. build, travel and step-over direction, origin, and how the frame was defined;
- `build_orientation_angle` and `build_plate_position`: where and how it sat in the build;
- `joining_zones`: for hybrid parts, the zone where two materials are joined, with method and bond type;
- `cellular_architecture`: for lattice parts, the designed unit cell, size, strut thickness and density;
- `integrated_sensor`: a sensor inside the part.

A **`Specimen`** is cut from a workpiece (`derived_from`). It records where and how:

- `extraction_location`: a `LocationInPart` with region, height above substrate, layer range or zone;
- `specimen_orientation` and `section_plane`, both in the workpiece frame;
- `surface_condition`, `specimen_geometry`, `specimen_size_class`, `specimen_standard`, `measured_cross_section`;
- `replicate_group` and `selection_rule`: which specimens are replicates, and how they were chosen.

## Values, events and other parts of records

- **`Quantity`** is the value node of every number: value, unit, quantity kind, role, bounds, statistic and derivation ([pattern 6](../design-patterns.md#pattern-6-values)). `Derivation` holds the method, inputs and constants of a derived value. `DatasetFusion` describes a dataset fused from several measurements.
- **`ProcessEvent`** records something that happened during an activity: an abort, a pause, a parameter change, a z correction, a tool or powder change, a sensor failure, excluded data or a monitoring alarm. Each event has a time and/or a layer and position.
- **`LocationInPart`** is reused wherever a place in a part matters: specimen extraction, joining zones, sensor positions.

## Experimental designs and calibration

- **`ExperimentalDesign`** links the runs of a parameter study ([pattern 11](../design-patterns.md#pattern-11-experimental-designs)). Its `design_factors` (`DesignFactor`) name the varied slots and their levels. A run points to the design with `part_of_design` and names its `design_point`.
- **`CalibrationMixin`** gives calibration slots to sensor configurations and integrated sensors: date, method, reference and accuracy. Areal topography instruments add a `TopographyCalibration` (material measure, metrological characteristics).

## Vocabularies used everywhere

- [DeviceKindEnum](#devicekindenum): kinds of machines, tools and sensors, bound to `type` of `Machine` and `Tool`.
- [InvestigatedPropertyEnum](#investigatedpropertyenum): about 130 properties that activities measure or compute, from `tensile_strength` to `melt_pool_geometry`, bound to `investigated_property`.
- [MaterialAttributeTypeEnum](#materialattributetypeenum) and [EquipmentAttributeTypeEnum](#equipmentattributetypeenum): types for generic attributes of materials, and of equipment and its configurations, e.g. the overhang of a tool ([pattern 5](../design-patterns.md#pattern-5-named-settings-and-generic-attributes)).

---

!!! abstract "Reference"
    Everything below is generated from the schema: the classes of this module, grouped by kind, then its vocabularies. To change it, edit the schema and run `just gen-module-docs`.

<!-- BEGIN GENERATED REFERENCE -->

<!-- Generated by scripts/gen_module_docs.py from the schema and tests/data/valid/. Edit the schema, not this block. -->

## Classes at a glance

| Class | Kind | Description |
|---|---|---|
| [ManufacturingProcess](#manufacturingprocess) | activity | Any production or preparation step (deposition, machining, heat treatment, specimen cutting, feedstock preparation). |
| [Procedure](#procedure) | plan | A standard operating procedure or standard parameter set (template, in the registry), or the procedure as run (inlined in the run, based_on a template, holding only the deltas). |
| [DeviceConfiguration](#deviceconfiguration) | plan | A set of settings for one machine or tool. |
| [ExperimentalDesign](#experimentaldesign) | plan | An experimental design in the registry that links runs — design type, factors, levels, responses and acceptance criterion. |
| [Machine](#machine) | registry record | An entry in the machine pool: a machine, instrument or sensor that is described once and referenced by IRI. |
| [Tool](#tool) | registry record | An entry in the tool list (torch, nozzle, processing head, contact tip, indenter, extensometer, grips). |
| [Material](#material) | registry record | A material input, described at lot level (wire lot, powder lot, substrate plate, strip or insert). |
| [Lubricant](#lubricant) | registry record | A material in the lubricant role, used as an input of a test or of a machining step. |
| [Workpiece](#workpiece) | registry record | A physical part: a wall or block produced by a manufacturing step, a purchased blank, or a new state of an existing part after a step such as heat treatment. |
| [Specimen](#specimen) | registry record | A specimen or section taken from a workpiece, with where and how it was taken. |
| [IntegratedSensor](#integratedsensor) | registry record | A sensor placed into a part during its manufacture (cast in, inserted during an AM build) that stays part of it. |
| [Quantity](#quantity) | value | A QuantitativeAttribute with an optional role and optional bounds (tolerance or window). |
| [LocationInPart](#locationinpart) | part of a record | Where in the workpiece a specimen or measurement was taken. |
| [Derivation](#derivation) | part of a record | Inlined record of how a derived value was obtained. |
| [ChemicalComposition](#chemicalcomposition) | part of a record | One element and its fraction, with basis, qualifier and source. |
| [ProcessEvent](#processevent) | part of a record | An event, intervention or data-quality annotation during an activity, with time and/or layer and position. |
| [CellularArchitecture](#cellulararchitecture) | part of a record | The designed cellular architecture of a lattice workpiece or design (inlined); all values are nominal (value role nominal or specified). |
| [JoiningZone](#joiningzone) | part of a record | The joining zone of a hybrid workpiece as a region of its own, inlined in the Workpiece. |
| [WorkpieceFrame](#workpieceframe) | part of a record | Inlined coordinate frame of a workpiece. |
| [TopographyCalibration](#topographycalibration) | part of a record | Inlined calibration record of an areal surface-topography instrument, held by CalibrationMixin. |
| [DatasetFusion](#datasetfusion) | part of a record | Inlined record of how a measured dataset was fused from several measurements, held by Derivation. |
| [DesignFactor](#designfactor) | part of a record | One varied setting of an experimental design, with its levels. |
| [ProcessStepMixin](#processstepmixin) | mixin | The recurring description every activity in this profile shares, after the metadata4ing processing-step pattern: what kind (rdf_type/type), when, with which machine, tools and configuration, following which procedure, with which inputs and outputs, as part of and before which other steps. |
| [TemplateMixin](#templatemixin) | mixin | Makes a plan reusable: it gets an IRI, a version and a status, and it can be based_on another template. |
| [EquipmentMixin](#equipmentmixin) | mixin | The identity and normal context of a machine or tool: who made it, which model and serial number, where it stands, what it can do, and the configuration it is normally used with. |
| [CalibrationMixin](#calibrationmixin) | mixin | Calibration record of a device configuration (sensor, powder feeder, scanner). |
| [Registry](#registry) | container | Container for the shared records: machine pool, tool list, material lots, standard procedures, standard configurations, and the workpieces and process steps that datasets refer to. |

**How to read the tables:**
- *Card.* `0..1` = optional, one value; `0..*` = optional, a list; `1` = required; *rec.* = recommended.
- *Range* (ref.) = give the IRI of a record kept elsewhere (usually the registry); (inlined) = write the record in place. *values:* names the vocabulary of a term slot.
- *Unit* is the typical unit (UCUM code) as a hint for forms; every value states its own unit (QUDT) in the record.
- *(narrowed)* marks an inherited slot whose range or cardinality the class restricts.

## Activities and datasets

What happened (activities) and what was published (datasets).

### ManufacturingProcess

is_a [EvaluatedActivity](../elements/EvaluatedActivity.md) · mixins [ProcessStepMixin](#processstepmixin) · class_uri `prov:Activity` · [schema reference](../elements/ManufacturingProcess.md)

Any production or preparation step (deposition, machining, heat treatment, specimen cutting, feedstock preparation). The kind goes into rdf_type/type; the settings into the realized Procedure.

<small>Mappings: close `m4i:ProcessingStep`, `pmd:PMD_0000833`</small>

> A step that changes an existing workpiece lists it in used_workpiece and the new state in generated_item (manifest D13).

Held by: `process_steps` of [Registry](#registry), `evaluated_activity` of [ProcessMonitoring](monitoring.md#processmonitoring), `is_about_activity` of [ProcessMonitoringDataset](monitoring.md#processmonitoringdataset), `is_about_activity` of [SimulationDataset](simulation.md#simulationdataset).

From DCAT-AP+ [EvaluatedActivity](../elements/EvaluatedActivity.md), among others: `title`, `description`, `type`, `has_part`, `part_of`, `has_qualitative_attribute`, `had_input_entity`, `had_output_entity`, `carried_out_by`, `started_at_time`, `ended_at_time`, `other_identifier`.

Specialised by: [DEDDeposition](deposition.md#deddeposition).

```mermaid
classDiagram
  direction LR
  EvaluatedActivity <|-- ManufacturingProcess
  ProcessStepMixin <|.. ManufacturingProcess
  class ProcessStepMixin {
    <<mixin>>
  }
  ManufacturingProcess --> "*" Material : used_material
  ManufacturingProcess --> "*" EvaluatedEntity : used_workpiece
  ManufacturingProcess --> "*" EvaluatedEntity : generated_item
  ManufacturingProcess *-- "0..1" Procedure : realized_plan
  ManufacturingProcess --> "0..1" ExperimentalDesign : part_of_design
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `id` | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `record_type` | `string` | 0..1 |  | Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose. |
| `used_material` | [Material](#material) (ref.) | 0..* rec. |  | Material consumed or transformed (wire lot, powder lot, substrate plate, insert).<br><small>Mappings: close `obo:OBI_0000293`</small> |
| `used_workpiece` | [EvaluatedEntity](../elements/EvaluatedEntity.md) (ref.) | 0..* rec. |  | An existing workpiece processed further (machining, heat treatment, repair, further deposition).<br><small>Mappings: close `obo:OBI_0000293`</small> |
| `generated_item` | [EvaluatedEntity](../elements/EvaluatedEntity.md) (ref.) | 0..* rec. |  | The workpiece(s) or specimen(s) produced by the step; several for multi-part build jobs.<br><small>Mappings: close `obo:OBI_0000299`</small> |
| `realized_plan` | [Procedure](#procedure) (inlined) | 0..1 |  | The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity. |
| `part_of_design` | [ExperimentalDesign](#experimentaldesign) (ref.) | 0..1 |  | The experimental design this run belongs to. |
| `design_point` | `string` | 0..1 |  | Run label or factor-level combination of the run within its design (e.g. "L9 run 4", "centre point 2"). |
| `has_quantitative_attribute` *(narrowed)* | [Quantity](#quantity) (inlined) | 0..* rec. |  | The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |

<details markdown="1">
<summary>Example: <code>ManufacturingProcess-001.yaml</code></summary>

[`tests/data/valid/ManufacturingProcess-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ManufacturingProcess-001.yaml)

```yaml
# A heat-treatment step: generic procedure, new workpiece state as output.
id: ex:run/heat-treatment-2026-002
title: ["Stress relief of wall 2026-002"]
type: {id: ex:vocab/stress-relief-annealing, title: "stress-relief annealing"}
started_at_time: "2026-11-05T08:00:00+01:00"
ended_at_time: "2026-11-05T14:30:00+01:00"
used_machine: [ex:machine/furnace-01]
used_workpiece: [ex:workpiece/wall-2026-002]
realized_plan:
  id: ex:run/heat-treatment-2026-002/procedure
  title: "Stress relief as run"
  based_on: ex:sop/stress-relief-600c-v1
generated_item: [ex:workpiece/wall-2026-002-sr]
precedes: [ex:run/cutting-2026-002]
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml), [`Registry-uc2-lathe-boring-bar.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc2-lathe-boring-bar.yaml).

## Plans: procedures and configurations

Templates (standard procedures, standard configurations) and the run nodes based on them.

### Procedure

is_a [Plan](../elements/Plan.md) · mixins [TemplateMixin](#templatemixin) · class_uri `prov:Plan` · [schema reference](../elements/Procedure.md)

A standard operating procedure or standard parameter set (template, in the registry), or the procedure as run (inlined in the run, based_on a template, holding only the deltas).

<small>Mappings: close `m4i:Method`, `obo:IAO_0000104`</small>

Held by: `realized_plan` of [ManufacturingProcess](#manufacturingprocess), `procedures` of [Registry](#registry), `realized_plan` of [ProcessMonitoring](monitoring.md#processmonitoring), `realized_plan` of [ServiceMonitoring](monitoring.md#servicemonitoring), `realized_plan` of [Characterization](characterization.md#characterization).

From DCAT-AP+ [Plan](../elements/Plan.md), among others: `id`, `title`, `description`, `type`, `has_quantitative_attribute`, `has_qualitative_attribute`.

Specialised by: [DEDProcedure](deposition.md#dedprocedure), [MaterialExtrusionProcedure](deposition.md#materialextrusionprocedure), [PBFProcedure](deposition.md#pbfprocedure), [FoamProductionProcedure](processing.md#foamproductionprocedure), [CoExtrusionProcedure](processing.md#coextrusionprocedure), [HotFormingProcedure](processing.md#hotformingprocedure), [MachiningProcedure](processing.md#machiningprocedure), [GrindingProcedure](processing.md#grindingprocedure), [CentrifugalCastingProcedure](processing.md#centrifugalcastingprocedure), [PowderMetallurgyProcedure](processing.md#powdermetallurgyprocedure), [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), [FeedstockPreparationProcedure](processing.md#feedstockpreparationprocedure), [SpecimenPreparationProcedure](processing.md#specimenpreparationprocedure), [HeatTreatmentProcedure](processing.md#heattreatmentprocedure), [TensileTestProcedure](characterization.md#tensiletestprocedure), [TribologicalTestProcedure](characterization.md#tribologicaltestprocedure), [HardnessTestProcedure](characterization.md#hardnesstestprocedure), [FatigueTestProcedure](characterization.md#fatiguetestprocedure), [MicroscopyProcedure](characterization.md#microscopyprocedure), [DiffractionProcedure](characterization.md#diffractionprocedure), [ComputedTomographyProcedure](characterization.md#computedtomographyprocedure), [CompositionAnalysisProcedure](characterization.md#compositionanalysisprocedure), [HoleDrillingProcedure](characterization.md#holedrillingprocedure), [RingCoreMillingProcedure](characterization.md#ringcoremillingprocedure), [ModelCalibration](simulation.md#modelcalibration), [SimulationProcedure](simulation.md#simulationprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `parameter_source` | [ParameterSourceEnum](#parametersourceenum) | 0..1 |  | Where the settings of this procedure came from (previous study, screening, design of experiments, model, vendor, proprietary data, trial and error). |
| `parameter_source_reference` | [Document](../elements/Document.md) (inlined) | 0..1 |  | The study, dataset, screening run or vendor document the settings were taken from.<br><small>Mappings: broad `obo:IAO_0000310`</small> |
| `based_on` *(narrowed)* | [Procedure](#procedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [Procedure](#procedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

<details markdown="1">
<summary>Example: <code>Procedure-001.yaml</code></summary>

[`tests/data/valid/Procedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Procedure-001.yaml)

```yaml
# A generic procedure template: settings without named slots go into the generic attributes.
id: ex:sop/stress-relief-600c-v1
title: "SOP stress relief 600 °C"
template_version: "1"
template_status: active
type: {id: ex:vocab/stress-relief-annealing, title: "stress-relief annealing"}
has_quantitative_attribute:
  - {title: "holding temperature", value: 600, unit: unit:DEG_C, has_quantity_type: quantitykind:Temperature}
  - {title: "holding time", value: 2, unit: unit:HR, has_quantity_type: quantitykind:Time}
has_qualitative_attribute:
  - {title: "furnace atmosphere", value: "argon"}
  - {title: "cooling", value: "furnace cooling"}
```

</details>

Also used in [`Characterization-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Characterization-001.yaml), [`CharacterizationDataset-uc1-ct.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc1-ct.yaml), [`CharacterizationDataset-uc1-hardness-M1.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc1-hardness-M1.yaml), [`CharacterizationDataset-uc2-roughness.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc2-roughness.yaml), [`ManufacturingProcess-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ManufacturingProcess-001.yaml) and 2 more.

### DeviceConfiguration

is_a [Plan](../elements/Plan.md) · mixins [TemplateMixin](#templatemixin) · class_uri `prov:Plan` · [schema reference](../elements/DeviceConfiguration.md)

A set of settings for one machine or tool. Standard configurations live in the registry; a run-specific configuration is based_on one and states only the changed settings.

<small>Mappings: close `m4i:Configuration`</small>

Held by: `uses_configuration` of [ProcessStepMixin](#processstepmixin), `standard_configuration` of [EquipmentMixin](#equipmentmixin), `device_configurations` of [Registry](#registry), `feeder_calibration` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin).

From DCAT-AP+ [Plan](../elements/Plan.md), among others: `id`, `title`, `description`, `type`, `has_quantitative_attribute`, `has_qualitative_attribute`.

Specialised by: [SensorConfiguration](monitoring.md#sensorconfiguration).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `configures` | [Device](../elements/Device.md) (ref.) | 0..1 |  | The machine or tool this configuration applies to.<br><small>Mappings: exact `m4i:configures`</small> |
| `configuration_file` | [Document](../elements/Document.md) (inlined) | 0..* |  | A machine program, parameter file or export that holds the configuration.<br><small>Mappings: close `m4i:hasFile`</small> |
| `sampling_rate` | [Quantity](#quantity) (inlined) | 0..* | `Hz` | Sampling or frame rate of the sensor.<br><small>Mappings: close `pmd:PMD_0025007`</small> |
| `based_on` *(narrowed)* | [DeviceConfiguration](#deviceconfiguration) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [DeviceConfiguration](#deviceconfiguration) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

<details markdown="1">
<summary>Example: <code>DeviceConfiguration-001.yaml</code></summary>

[`tests/data/valid/DeviceConfiguration-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DeviceConfiguration-001.yaml)

```yaml
# A run-specific configuration: based on the standard pyrometer set-up, one setting changed.
id: ex:run/waam-2026-001/pyrometer-config
title: "Pyrometer set-up for run waam-2026-001"
based_on: ex:config/optris-ct-std
configures: ex:machine/optris-ct-01
sampling_rate:
  - {value: 100, unit: unit:HZ, has_quantity_type: quantitykind:Frequency}
```

</details>

Also used in [`DEDDeposition-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-001.yaml), [`ProcessMonitoring-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoring-001.yaml), [`ProcessMonitoringDataset-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoringDataset-001.yaml), [`ProcessMonitoringDataset-uc1-monitoring.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoringDataset-uc1-monitoring.yaml), [`ProcessMonitoringDataset-uc2-cutting-forces.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoringDataset-uc2-cutting-forces.yaml) and 4 more.

### ExperimentalDesign

is_a [Plan](../elements/Plan.md) · class_uri `prov:Plan` · [schema reference](../elements/ExperimentalDesign.md)

An experimental design in the registry that links runs — design type, factors, levels, responses and acceptance criterion.

<small>Mappings: broad `obo:IAO_0000104`</small>

Held by: `part_of_design` of [ManufacturingProcess](#manufacturingprocess), `experimental_designs` of [Registry](#registry).

From DCAT-AP+ [Plan](../elements/Plan.md), among others: `title`, `description`, `type`.

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `id` | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `design_type` | [DesignTypeEnum](#designtypeenum) | 0..1 |  | Type of design (full factorial, fractional factorial, Taguchi orthogonal array, central composite, one factor at a time, screening). |
| `design_factors` | [DesignFactor](#designfactor) (inlined) | 0..* |  | The varied settings (slot names) with their levels.<br><small>Mappings: broad `pmd:PMD_0000008`</small> |
| `design_responses` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..* |  | The properties evaluated for each run (e.g. track width, dilution, porosity).<br><small>Mappings: related `obo:RO_0009006`</small> |
| `number_of_runs` | `integer` | 0..1 |  | Number of runs of the design, including centre points and replicates. |
| `number_of_replicates` | `integer` | 0..1 |  | Number of repetitions per design point. |
| `acceptance_criterion` | `string` | 0..1 |  | Criterion a run must meet to be accepted (e.g. pore area &lt; 0.1 %, relative density ≥ 99 %, no spatter).<br><small>Mappings: close `obo:IAO_0000005`</small> |
| `process_window` | [Quantity](#quantity) (inlined) | 0..* |  | Allowed or resulting ranges of settings, stating whether they are a constraint, a result or a vendor envelope. |

<details markdown="1">
<summary>Example: <code>ExperimentalDesign-001.yaml</code></summary>

[`tests/data/valid/ExperimentalDesign-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ExperimentalDesign-001.yaml)

```yaml
# A registry record that links the runs of a parameter study. Each run points to it with
# part_of_design and names its design point; the factors use slot names of the procedure.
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
  - {id: dp_mse_vocab:track_cross_section_geometry, title: "track cross-section geometry"}
number_of_runs: 4
number_of_replicates: 2
acceptance_criterion: "relative density of at least 99.5 % in all replicates"
```

</details>

## Equipment, materials and parts

Records with an IRI of their own, kept in the registry and referenced from activities.

### Machine

is_a [Device](../elements/Device.md) · mixins [EquipmentMixin](#equipmentmixin) · class_uri `prov:Agent` · [schema reference](../elements/Machine.md)

An entry in the machine pool: a machine, instrument or sensor that is described once and referenced by IRI. Holds only facts that stay true across runs; run-specific settings go into a DeviceConfiguration.

<small>Mappings: close `m4i:Tool`, `pmd:PMD_0000602`</small>

Held by: `used_machine` of [ProcessStepMixin](#processstepmixin), `machines` of [Registry](#registry).

From DCAT-AP+ [Device](../elements/Device.md), among others: `title`, `description`, `part_of`, `has_qualitative_attribute`, `other_identifier`.

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `firmware_version` | `string` | 0..1 |  | Firmware and, for synergic power sources, the version of the internal characteristic-line database.<br><small>Mappings: broad `obo:IAO_0000010`</small> |
| `id` *(narrowed)* | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `has_part` *(narrowed)* | [Device](../elements/Device.md) (ref.) | 0..* |  | The slot to specify parts of a Device that are themselves Devices. |
| `has_quantitative_attribute` *(narrowed)* | [Quantity](#quantity) (inlined) | 0..* rec. |  | The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |
| `type` *(narrowed)* | [DefinedTerm](../elements/DefinedTerm.md) (inlined)<br>values: [DeviceKindEnum](#devicekindenum) | 0..1 |  | This slot is described in more detail within the class in which it is used. |

<details markdown="1">
<summary>Example: <code>Machine-001.yaml</code></summary>

[`tests/data/valid/Machine-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Machine-001.yaml)

```yaml
# A machine-pool entry. Only facts that stay true across runs.
id: ex:machine/ewm-titan-xq-400
title: "Welding power source"
type: {id: ex:vocab/welding-power-source, title: "welding power source"}
manufacturer: "EWM"
model_name: "Titan XQ 400 AC puls"
serial_number: "SN-PLACEHOLDER-001"
located_in: {title: "Additive manufacturing lab, hall 2"}
capable_of:
  - {id: ex:vocab/gmaw-waam, title: "GMAW-based wire arc additive manufacturing"}
standard_configuration: ex:config/titan-xq-400-std
has_quantitative_attribute:
  - {title: "rated current", value: 400, unit: unit:A, has_quantity_type: quantitykind:ElectricCurrent, value_role: nominal}
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml), [`Registry-uc2-lathe-boring-bar.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc2-lathe-boring-bar.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

### Tool

is_a [Device](../elements/Device.md) · mixins [EquipmentMixin](#equipmentmixin) · class_uri `prov:Agent` · [schema reference](../elements/Tool.md)

An entry in the tool list (torch, nozzle, processing head, contact tip, indenter, extensometer, grips). Can be mounted on a machine (part_of).

<small>Mappings: exact `m4i:Tool`; broad `pmd:PMD_0000602`</small>

Held by: `used_tool` of [ProcessStepMixin](#processstepmixin), `tools` of [Registry](#registry).

From DCAT-AP+ [Device](../elements/Device.md), among others: `title`, `description`, `has_part`, `has_qualitative_attribute`, `other_identifier`.

Specialised by: [CuttingTool](processing.md#cuttingtool).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `is_consumable` | `boolean` | 0..1 |  | True for tools that wear and are replaced (contact tip, nozzle, cutting insert). |
| `id` *(narrowed)* | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `part_of` *(narrowed)* | [Device](../elements/Device.md) (ref.) | 0..* |  | The slot to provide the AgenticEntity of which theAgenticEntity is a part. |
| `has_quantitative_attribute` *(narrowed)* | [Quantity](#quantity) (inlined) | 0..* rec. |  | The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |
| `type` *(narrowed)* | [DefinedTerm](../elements/DefinedTerm.md) (inlined)<br>values: [DeviceKindEnum](#devicekindenum) | 0..1 |  | This slot is described in more detail within the class in which it is used. |

<details markdown="1">
<summary>Example: <code>Tool-001.yaml</code></summary>

[`tests/data/valid/Tool-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Tool-001.yaml)

```yaml
# A tool-list entry: a consumable insert mounted on a boring bar.
id: ex:tool/insert-ccmt-09
title: "Turning insert CCMT 09T304"
type: {id: ex:vocab/cutting-insert, title: "cutting insert"}
manufacturer: "PLACEHOLDER"
is_consumable: true
part_of: [ex:tool/boring-bar-01]
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc2-lathe-boring-bar.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc2-lathe-boring-bar.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

### Material

is_a [Entity](../elements/Entity.md) · class_uri `prov:Entity` · [schema reference](../elements/Material.md)

A material input, described at lot level (wire lot, powder lot, substrate plate, strip or insert). The form goes into feedstock_form, the certificate values into chemical_composition and the attributes.

<small>Mappings: close `pmd:PMD_0000000`</small>

Held by: `made_of` of [Workpiece](#workpiece), `used_material` of [ManufacturingProcess](#manufacturingprocess), `materials` of [Registry](#registry), `joined_materials` of [JoiningZone](#joiningzone), `interlayer_material` of [MultiMaterialDesignMixin](deposition.md#multimaterialdesignmixin), `fed_material` of [MaterialFeed](deposition.md#materialfeed), `blowing_agent` of [FoamProductionProcedure](processing.md#foamproductionprocedure).

From DCAT-AP+ [Entity](../elements/Entity.md), among others: `title`, `description`, `type`, `has_part`, `part_of`, `has_qualitative_attribute`, `other_identifier`.

Specialised by: [Lubricant](#lubricant).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `id` | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `material_designation` | `string` | 0..1 |  | Standard designation, classification or material number (e.g. "AWS A5.18 ER70S-6", "1.4542").<br><small>Mappings: broad `obo:IAO_0020000`</small> |
| `lot_number` | `string` | 0..1 |  | Lot, batch or heat number of the supplier.<br><small>Mappings: broad `obo:IAO_0020000`</small> |
| `supplier` | `string` | 0..1 |  | Company that supplied the lot.<br><small>Mappings: related `obo:OBI_0000304`</small> |
| `certificate` | [Document](../elements/Document.md) (inlined) | 0..1 |  | Inspection certificate of the lot (e.g. EN 10204 3.1) with its values.<br><small>Mappings: broad `obo:IAO_0000310`</small> |
| `feedstock_form` | [FeedstockFormEnum](#feedstockformenum) | 0..1 |  | Physical form of the lot (wire, powder, strip, sheet, plate, bar, insert). |
| `wire_diameter` | [Quantity](#quantity) (inlined) | 0..* | `mm` | Nominal wire diameter.<br><small>Mappings: broad `pmd:PMD_0050051`</small> |
| `chemical_composition` | [ChemicalComposition](#chemicalcomposition) (inlined) | 0..* |  | Composition of the lot, each value with basis, qualifier and source (certificate, specification, measured); includes O, N, H when known.<br><small>Mappings: close `pmd:PMD_0000551`</small> |
| `delivery_condition` | `string` | 0..1 |  | Condition of a semi-finished substrate or insert as delivered (hot-rolled, cold-rolled, annealed, sintered). |
| `particle_size_range` | [Quantity](#quantity) (inlined) | 0..* | `um` | Nominal particle size range or sieve cut (lower and upper bound) of a powder lot.<br><small>Mappings: broad `pmd:PMD_0020335`</small> |
| `particle_size_d50` | [Quantity](#quantity) (inlined) | 0..* | `um` | Median particle size (D50) of a powder lot; state the method and basis.<br><small>Mappings: broad `pmd:PMD_0050051`</small> |
| `particle_size_method` | [ParticleSizeMethodEnum](#particlesizemethodenum) | 0..1 |  | Method of the size data (sieve specification, sieve analysis, laser diffraction, image analysis). |
| `particle_morphology` | [ParticleMorphologyEnum](#particlemorphologyenum) | 0..1 |  | Particle shape class of a powder (spherical, spherical with satellites, irregular, angular).<br><small>Mappings: broad `pmd:PMD_0050155`</small> |
| `production_route` | [ProductionRouteEnum](#productionrouteenum) | 0..1 |  | How the feedstock was produced (gas or argon atomisation, water atomisation, plasma rotating electrode, drawing, rolling). |
| `reuse_count` | `integer` | 0..1 |  | Number of build cycles the powder of this lot has gone through (0 for virgin powder). |
| `virgin_fraction` | [Quantity](#quantity) (inlined) | 0..* | `%` | Share of virgin powder in a lot blended from used and fresh powder.<br><small>Mappings: broad `pmd:PMD_0020102`</small> |
| `record_type` | `string` | 0..1 |  | Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose. |
| `has_quantitative_attribute` *(narrowed)* | [Quantity](#quantity) (inlined) | 0..* rec. |  | The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |

<details markdown="1">
<summary>Example: <code>Material-001.yaml</code></summary>

[`tests/data/valid/Material-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Material-001.yaml)

```yaml
# A material lot with its certificate.
id: ex:material/wire-er70s6-lot-4711
title: ["ER70S-6 wire, lot 4711"]
type: {id: ex:vocab/wire, title: "wire feedstock"}
material_designation: "EN ISO 14341-A G 42 3 M21 3Si1"
lot_number: "4711"
supplier: "PLACEHOLDER"
certificate: {id: ex:docs/cert-4711.pdf, title: "Inspection certificate 3.1"}
has_quantitative_attribute:
  - {title: "nominal wire diameter", value: 1.2, unit: unit:MilliM, has_quantity_type: quantitykind:Diameter, value_role: nominal}
```

</details>

<details markdown="1">
<summary>Example: <code>Material-002.yaml</code></summary>

[`tests/data/valid/Material-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Material-002.yaml)

```yaml
# A powder lot for laser DED. The certificate composition is a list of ChemicalComposition
# entries (one per element, with basis, qualifier and source). Settings that have no named
# slot are generic attributes whose type comes from the material attribute-type vocabulary.
id: ex:material/powder-316l-lot-2026-17
title: ["316L powder, lot 2026-17"]
record_type: Material
material_designation: "AISI 316L (1.4404)"
lot_number: "2026-17"
supplier: "PLACEHOLDER powder supplier"
certificate: {id: ex:docs/powder-316l-lot-2026-17-certificate.pdf, title: "Inspection certificate EN 10204 3.1"}
feedstock_form: powder
production_route: gas_atomisation
particle_morphology: spherical
particle_size_method: laser_diffraction
particle_size_d50:
  - {value: 72, unit: unit:MicroM, has_quantity_type: quantitykind:Length, value_role: measured}
reuse_count: 0
chemical_composition:
  - element: Cr
    fraction:
      - {value: 17.4, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
    composition_basis: mass_fraction
    composition_source: certificate
  - element: Ni
    fraction:
      - {value: 12.1, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
    composition_basis: mass_fraction
    composition_source: certificate
  - element: Mo
    fraction:
      - {value: 2.4, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
    composition_basis: mass_fraction
    composition_source: certificate
  - element: C
    fraction:
      - {value: 0.03, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
    composition_basis: mass_fraction
    fraction_qualifier: maximum
    composition_source: specification
  # the balance element needs no number
  - element: Fe
    composition_basis: mass_fraction
    fraction_qualifier: balance
    composition_source: certificate
has_quantitative_attribute:
  - title: "D10"
    type: {id: dp_mse_vocab:particle_size_d10, title: "particle size D10"}
    value: 48
    unit: unit:MicroM
    has_quantity_type: quantitykind:Length
    value_role: measured
  - title: "D90"
    type: {id: dp_mse_vocab:particle_size_d90, title: "particle size D90"}
    value: 101
    unit: unit:MicroM
    has_quantity_type: quantitykind:Length
    value_role: measured
  - title: "Hall flow time"
    type: {id: dp_mse_vocab:flowability, title: "flowability"}
    value: 15.2
    unit: unit:SEC
    has_quantity_type: quantitykind:Time
    reported_value: "15.2 s/50 g"
    value_role: measured
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc2-lathe-boring-bar.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc2-lathe-boring-bar.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

### Lubricant

is_a [Material](#material) · class_uri `prov:Entity` · [schema reference](../elements/Lubricant.md)

A material in the lubricant role, used as an input of a test or of a machining step. Lot number reuses lot_number.

<small>Mappings: related `pmd:PMD_0025026`</small>

Held by: `impregnation_lubricant` of [PowderMetallurgyProcedure](processing.md#powdermetallurgyprocedure), `lubricant` of [TribologicalTestProcedure](characterization.md#tribologicaltestprocedure).

Has every slot of [Material](#material).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `lubricant_designation` | `string` | 0..1 |  | Product name or reference-oil name (e.g. FVA 2, FVA 3), with additives. |
| `viscosity_grade` | `string` | 0..1 |  | Viscosity class (ISO VG, SAE grade). |
| `base_oil` | [BaseOilEnum](#baseoilenum) | 0..1 |  | Base oil (mineral, PAO, PAG, ester) and, for greases, the thickener. |
| `kinematic_viscosity` | [Quantity](#quantity) (inlined) | 0..* | `mm2/s` | Kinematic viscosity at a stated temperature (usually 40 and 100 °C).<br><small>Mappings: exact `pmd:PMD_0080177`</small> |
| `lubricant_density` | [Quantity](#quantity) (inlined) | 0..* | `kg/m3` | Density at a stated temperature (usually 15 °C).<br><small>Mappings: close `pmd:PMD_0000597`</small> |

### Workpiece

is_a [EvaluatedEntity](../elements/EvaluatedEntity.md) · class_uri `prov:Entity` · [schema reference](../elements/Workpiece.md)

A physical part: a wall or block produced by a manufacturing step, a purchased blank, or a new state of an existing part after a step such as heat treatment.

<small>Mappings: broad `obo:BFO_0000030`</small>

> Decided (manifest D13): a step that changes the material state produces a new Workpiece with its own IRI, derived_from the previous state, and specimens point to the state they were cut from.

> Rule of thumb for a new state: a later measurement would give a different result because of the step. New IRI: heat treatment, machining, surface treatment (peening, coating), repair or further deposition. Same IRI: non-destructive measurements (CT, scanning, visual inspection), storage, transport.

Held by: `workpieces` of [Registry](#registry), `evaluated_entity` of [ServiceMonitoring](monitoring.md#servicemonitoring), `test_part` of [TestAssembly](characterization.md#testassembly).

From DCAT-AP+ [EvaluatedEntity](../elements/EvaluatedEntity.md), among others: `title`, `description`, `type`, `has_part`, `part_of`, `has_qualitative_attribute`, `other_identifier`.

```mermaid
classDiagram
  direction LR
  EvaluatedEntity <|-- Workpiece
  Workpiece --> "0..1" EvaluatedEntity : derived_from
  Workpiece --> "*" Material : made_of
  Workpiece *-- "0..1" IntegratedSensor : integrated_sensor
  Workpiece *-- "0..1" WorkpieceFrame : workpiece_frame
  Workpiece *-- "*" JoiningZone : joining_zones
  Workpiece *-- "0..1" CellularArchitecture : cellular_architecture
  Workpiece --> "*" Activity : was_generated_by
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `id` | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `derived_from` | [EvaluatedEntity](../elements/EvaluatedEntity.md) (ref.) | 0..1 |  | The workpiece or state this one was cut, machined or treated from.<br><small>Mappings: close `obo:RO_0001000`</small> |
| `made_of` | [Material](#material) (ref.) | 0..* |  | The material lot(s) a workpiece consists of, when no generating step is recorded (purchased blanks, bar stock). For built parts this follows from the step's used_material.<br><small>Mappings: related `obo:BFO_0000051`</small> |
| `integrated_sensor` | [IntegratedSensor](#integratedsensor) (inlined) | 0..1 |  | A sensor integrated into the part during its manufacture; it stays part of the workpiece and can record in later steps and in use.<br><small>Mappings: broad `obo:BFO_0000051`</small> |
| `workpiece_frame` | [WorkpieceFrame](#workpieceframe) (inlined) | 0..1 |  | Coordinate frame of the workpiece (build, travel or scan and step-over directions, origin).<br><small>Mappings: broad `obo:IAO_0000027`</small> |
| `build_orientation_angle` | [Quantity](#quantity) (inlined) | 0..* | `deg` | Angle between a stated part axis and the build platform as the part was built (e.g. 0°, 45°, 90°).<br><small>Mappings: broad `pmd:PMD_0001035`</small> |
| `build_plate_position` | `string` | 0..1 |  | Position of the workpiece on the build plate or in the build job (e.g. centre, corner, slot number, coordinates).<br><small>Mappings: related `obo:RO_0001025`</small> |
| `condition_designation` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..1 |  | Short label of the material state (as-deposited, solution-treated, H900, stress-relieved, machined).<br><small>Mappings: related `pmd:PMD_0000068`</small> |
| `material_origin` | [MaterialOriginEnum](#materialoriginenum) | 0..1 |  | How the material of the workpiece was made (additive, wrought, cast, other); marks reference material tested alongside AM parts. |
| `joining_zones` | [JoiningZone](#joiningzone) (inlined) | 0..* |  | Joining zones of a hybrid workpiece, each as a region of its own. |
| `cellular_architecture` | [CellularArchitecture](#cellulararchitecture) (inlined) | 0..1 |  | The designed cellular architecture of a lattice workpiece (on a Workpiece) or of the build design (on a PBFProcedure). |
| `was_generated_by` *(narrowed)* | [Activity](../elements/Activity.md) (ref.) | 0..* |  | A slot to provide the Activity which created the EvaluatedEntity. |
| `has_quantitative_attribute` *(narrowed)* | [Quantity](#quantity) (inlined) | 0..* rec. |  | The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |

<details markdown="1">
<summary>Example: <code>Workpiece-001.yaml</code></summary>

[`tests/data/valid/Workpiece-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Workpiece-001.yaml)

```yaml
# The heat-treated state of a wall: a new workpiece derived from the as-built one.
id: ex:workpiece/wall-2026-002-sr
title: ["Wall 2026-002, stress relieved"]
type: {id: ex:vocab/thin-wall, title: "wall"}
derived_from: ex:workpiece/wall-2026-002
was_generated_by: [ex:run/heat-treatment-2026-002]
```

</details>

<details markdown="1">
<summary>Example: <code>Workpiece-002.yaml</code></summary>

[`tests/data/valid/Workpiece-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Workpiece-002.yaml)

```yaml
# A hybrid workpiece: a forged shaft with a bearing seat deposited by plasma-transferred-arc
# (PTA) deposition welding. It carries its own coordinate frame, the joining zone as a region
# of its own, and a sensor that was placed into the part during the deposition and stays
# part of it.
id: ex:workpiece/hybrid-shaft-2026-07
title: ["Hybrid shaft 2026-07, as built"]
type: {id: ex:vocab/hybrid-shaft, title: "hybrid shaft"}
made_of: [ex:material/bar-20mncr5-lot-0815, ex:material/powder-stellite6-lot-2026-02]
was_generated_by: [ex:run/pta-2026-007]
condition_designation: {id: ex:vocab/as-built, title: "as built"}
workpiece_frame:
  build_direction: z_axis
  travel_direction: x_axis
  frame_origin: "centre of the shaft end face on the forged side"
  frame_definition_method: fixture
joining_zones:
  - joined_materials: [ex:material/bar-20mncr5-lot-0815, ex:material/powder-stellite6-lot-2026-02]
    joining_method: pta_deposition_welding
    bond_type: metallurgical
    zone_location:
      region_label: "interface forged core / deposited seat"
      height_above_substrate:
        - {value: 0, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
integrated_sensor:
  id: ex:sensor/hybrid-shaft-2026-07-tc1
  title: "Thermocouple in bearing seat"
  type: {id: dp_mse_vocab:thermocouple, title: "thermocouple"}
  integration_route: {id: dp_mse_vocab:inserted_during_build, title: "inserted during build"}
  integrated_during: ex:run/pta-2026-007
  sensor_location:
    region_label: "bearing seat, 2 mm below the running surface"
  calibration_date: "2026-11-20T10:00:00+01:00"
  calibration_method: "comparison in a calibration furnace after integration"
  characteristics_after_integration:
    - title: "offset at 200 °C"
      value: 1.8
      unit: unit:DEG_C
      has_quantity_type: quantitykind:Temperature
      value_role: measured
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml), [`Registry-uc2-lathe-boring-bar.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc2-lathe-boring-bar.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

### Specimen

is_a [EvaluatedEntity](../elements/EvaluatedEntity.md) · class_uri `prov:Entity` · [schema reference](../elements/Specimen.md)

A specimen or section taken from a workpiece, with where and how it was taken.

<small>Mappings: related `pmd:PMD_0000919`</small>

Held by: `specimens` of [Registry](#registry).

From DCAT-AP+ [EvaluatedEntity](../elements/EvaluatedEntity.md), among others: `title`, `description`, `type`, `has_part`, `part_of`, `has_qualitative_attribute`, `other_identifier`.

```mermaid
classDiagram
  direction LR
  EvaluatedEntity <|-- Specimen
  Specimen --> "0..1" EvaluatedEntity : derived_from
  Specimen *-- "0..1" LocationInPart : extraction_location
  Specimen --> "*" Activity : was_generated_by
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `id` | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `derived_from` | [EvaluatedEntity](../elements/EvaluatedEntity.md) (ref.) | 0..1 rec. |  | The workpiece or state this one was cut, machined or treated from.<br><small>Mappings: close `obo:RO_0001000`</small> |
| `extraction_location` | [LocationInPart](#locationinpart) (inlined) | 0..1 |  | Where in the workpiece the specimen was taken.<br><small>Mappings: related `obo:RO_0001025`</small> |
| `specimen_orientation` | [SpecimenOrientationEnum](#specimenorientationenum) | 0..1 |  | Specimen axis relative to the workpiece frame (along build direction, along travel direction, transverse, other). |
| `surface_condition` | [SurfaceConditionEnum](#surfaceconditionenum) | 0..1 |  | Surface condition at test (as built, machined, ground, polished).<br><small>Mappings: broad `pmd:PMD_0020308`</small> |
| `specimen_geometry` | `string` | 0..1 |  | Specimen type and nominal geometry, e.g. "ISO 6892-1 round, d0 = 4 mm, L0 = 20 mm".<br><small>Mappings: broad `pmd:PMD_0050155`</small> |
| `orientation_angle` | [Quantity](#quantity) (inlined) | 0..* | `deg` | Angle between the specimen axis and the build direction (0° = along BD), for orientations an enumeration cannot express.<br><small>Mappings: broad `pmd:PMD_0001035`</small> |
| `section_plane` | [SectionPlaneEnum](#sectionplaneenum) | 0..1 |  | Plane of a section or specimen face in the workpiece frame (e.g. BD–SD, XY, YZ, XZ).<br><small>Mappings: related `obo:BFO_0000009`</small> |
| `specimen_size_class` | [SpecimenSizeClassEnum](#specimensizeclassenum) | 0..1 |  | Size class of the specimen (standard, sub-size, miniature, micro). |
| `specimen_standard` | [Standard](../elements/Standard.md) (inlined) | 0..1 |  | Standard the specimen geometry follows (e.g. ASTM E8/E8M, DIN 50125, ASTM E466).<br><small>Mappings: close `pmd:PMD_0001026`</small> |
| `measured_cross_section` | [Quantity](#quantity) (inlined) | 0..* | `mm2` | Cross-section of the gauge section measured before the test (value role measured), with number of measurements.<br><small>Mappings: close `tto:TTO_0000026`</small> |
| `condition_designation` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..1 |  | Short label of the material state (as-deposited, solution-treated, H900, stress-relieved, machined).<br><small>Mappings: related `pmd:PMD_0000068`</small> |
| `replicate_group` | `string` | 0..1 |  | Identifier of the statistical set the specimen belongs to (same condition, orientation and location).<br><small>Mappings: close `obo:RO_0002350`</small> |
| `selection_rule` | `string` | 0..1 |  | Why this specimen was selected for treatment or testing (e.g. lowest porosity), or why others were excluded. |
| `was_generated_by` *(narrowed)* | [Activity](../elements/Activity.md) (ref.) | 0..* |  | A slot to provide the Activity which created the EvaluatedEntity. |
| `has_quantitative_attribute` *(narrowed)* | [Quantity](#quantity) (inlined) | 0..* rec. |  | The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |

<details markdown="1">
<summary>Example: <code>Specimen-001.yaml</code></summary>

[`tests/data/valid/Specimen-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Specimen-001.yaml)

```yaml
# A tensile specimen with where and how it was taken.
id: ex:specimen/wall-2026-001-V1
title: ["Tensile specimen V1 from wall 2026-001"]
type: {id: ex:vocab/tensile-specimen, title: "tensile specimen"}
derived_from: ex:workpiece/wall-2026-001
was_generated_by: [ex:run/cutting-2026-001]
extraction_location:
  region_label: "middle"
  height_above_substrate:
    - {value: 35, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
specimen_orientation: along_build_direction
surface_condition: machined
specimen_geometry: "round, neck diameter 4 mm, length 22 mm"
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml).

### IntegratedSensor

is_a [Device](../elements/Device.md) · mixins [CalibrationMixin](#calibrationmixin) · class_uri `prov:Agent` · [schema reference](../elements/IntegratedSensor.md)

A sensor placed into a part during its manufacture (cast in, inserted during an AM build) that stays part of it. Integration changes the sensor, so the calibration after integration is the one that holds for its data.

<small>Mappings: broad `pmd:PMD_0000602`</small>

Held by: `integrated_sensor` of [Workpiece](#workpiece).

From DCAT-AP+ [Device](../elements/Device.md), among others: `title`, `description`, `has_part`, `part_of`, `has_qualitative_attribute`, `other_identifier`.

```mermaid
classDiagram
  direction LR
  Device <|-- IntegratedSensor
  CalibrationMixin <|.. IntegratedSensor
  class CalibrationMixin {
    <<mixin>>
  }
  IntegratedSensor --> "0..1" Activity : integrated_during
  IntegratedSensor *-- "0..1" LocationInPart : sensor_location
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `integration_route` | [DefinedTerm](../elements/DefinedTerm.md) (inlined)<br>values: [IntegrationRouteEnum](#integrationrouteenum) | 0..1 |  | How the sensor got into or onto the part, from the list of integration routes (cast in, inserted during the build, applied to the surface). |
| `integrated_during` | [Activity](../elements/Activity.md) (ref.) | 0..1 |  | The manufacturing step during which the sensor was integrated (a casting, a build stage); its record holds the conditions the sensor had to survive (melt and die temperature, pressure, heat input).<br><small>Mappings: broad `obo:RO_0000056`</small> |
| `sensor_location` | [LocationInPart](#locationinpart) (inlined) | 0..1 |  | Where the sensor sits in the part, and its distance from the neutral plane or the load path. |
| `insulation_and_connection` | `string` | 0..1 |  | Electrical insulation of the sensor from the part (e.g. screen-printed thick-film layers) and how the signal leaves the part (wires, contacts, wireless). |
| `characteristics_before_integration` | [Quantity](#quantity) (inlined) | 0..* |  | Sensor characteristics measured before integration (resistance, gauge factor, temperature coefficient of resistance), to show how integration changed them. |
| `characteristics_after_integration` | [Quantity](#quantity) (inlined) | 0..* |  | The same characteristics measured after integration; these hold for the data the sensor records. |
| `settling_cycles` | `integer` | 0..1 |  | Number of load cycles before the signal was stable and in phase with the load; data recorded before are run-in. |
| `type` *(narrowed)* | [DefinedTerm](../elements/DefinedTerm.md) (inlined)<br>values: [DeviceKindEnum](#devicekindenum) | 0..1 |  | This slot is described in more detail within the class in which it is used. |
| `id` *(narrowed)* | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `has_quantitative_attribute` *(narrowed)* | [Quantity](#quantity) (inlined) | 0..* rec. |  | The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |

Used in [`Workpiece-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Workpiece-002.yaml).

## Values

Value nodes for numbers with unit and role.

### Quantity

is_a [QuantitativeAttribute](../elements/QuantitativeAttribute.md) · class_uri `qudt:Quantity` · [schema reference](../elements/Quantity.md)

A QuantitativeAttribute with an optional role and optional bounds (tolerance or window). Absent role means specified.

<small>Mappings: close `obo:OBI_0001931`</small>

Held by: `has_quantitative_attribute` of [TemplateMixin](#templatemixin), `has_quantitative_attribute` of [Machine](#machine), `has_quantitative_attribute` of [Tool](#tool), `sampling_rate` of [DeviceConfiguration](#deviceconfiguration), `wire_diameter` of [Material](#material), `particle_size_range` of [Material](#material), `particle_size_d50` of [Material](#material), `virgin_fraction` of [Material](#material), `has_quantitative_attribute` of [Material](#material), `build_orientation_angle` of [Workpiece](#workpiece), `has_quantitative_attribute` of [Workpiece](#workpiece), `orientation_angle` of [Specimen](#specimen), `measured_cross_section` of [Specimen](#specimen), `has_quantitative_attribute` of [Specimen](#specimen), `height_above_substrate` of [LocationInPart](#locationinpart), `position_along_path` of [LocationInPart](#locationinpart), `distance_from_side` of [LocationInPart](#locationinpart), `has_quantitative_attribute` of [ManufacturingProcess](#manufacturingprocess), `derivation_input` of [Derivation](#derivation), `assumed_constant` of [Derivation](#derivation), `fraction` of [ChemicalComposition](#chemicalcomposition), `at_position` of [ProcessEvent](#processevent), `unit_cell_size` of [CellularArchitecture](#cellulararchitecture), `design_volume_fraction` of [CellularArchitecture](#cellulararchitecture), `nominal_strut_thickness` of [CellularArchitecture](#cellulararchitecture), `nominal_pore_size` of [CellularArchitecture](#cellulararchitecture), `skin_thickness` of [CellularArchitecture](#cellulararchitecture), `kinematic_viscosity` of [Lubricant](#lubricant), `lubricant_density` of [Lubricant](#lubricant), `characteristics_before_integration` of [IntegratedSensor](#integratedsensor), `characteristics_after_integration` of [IntegratedSensor](#integratedsensor), `has_quantitative_attribute` of [IntegratedSensor](#integratedsensor), `process_window` of [ExperimentalDesign](#experimentaldesign), `calibration_accuracy` of [CalibrationMixin](#calibrationmixin), `metrological_characteristics` of [TopographyCalibration](#topographycalibration), `registration_residual` of [DatasetFusion](#datasetfusion), `factor_levels` of [DesignFactor](#designfactor), `deposition_time` of [DEDDeposition](deposition.md#deddeposition), `total_build_time` of [DEDDeposition](deposition.md#deddeposition), `deposition_efficiency` of [DEDDeposition](deposition.md#deddeposition), `ambient_temperature` of [DEDDeposition](deposition.md#deddeposition), `ambient_humidity` of [DEDDeposition](deposition.md#deddeposition), `control_sampling_time` of [DEDProcedure](deposition.md#dedprocedure), `travel_speed` of [DepositionPathSettingsMixin](deposition.md#depositionpathsettingsmixin), `layer_rotation_angle` of [DepositionPathSettingsMixin](deposition.md#depositionpathsettingsmixin), `oscillation_amplitude` of [DepositionPathSettingsMixin](deposition.md#depositionpathsettingsmixin), `oscillation_frequency` of [DepositionPathSettingsMixin](deposition.md#depositionpathsettingsmixin), `hatch_distance` of [DepositionPathSettingsMixin](deposition.md#depositionpathsettingsmixin), `track_overlap` of [DepositionPathSettingsMixin](deposition.md#depositionpathsettingsmixin), `programmed_layer_height` of [DepositionPathSettingsMixin](deposition.md#depositionpathsettingsmixin), `torch_angle` of [DepositionPathSettingsMixin](deposition.md#depositionpathsettingsmixin), `composition_step` of [MultiMaterialDesignMixin](deposition.md#multimaterialdesignmixin), `gradation_exponent` of [MultiMaterialDesignMixin](deposition.md#multimaterialdesignmixin), `feed_rate` of [MaterialFeed](deposition.md#materialfeed), `feeder_setpoint` of [MaterialFeed](deposition.md#materialfeed), `designed_fraction` of [MaterialFeed](deposition.md#materialfeed), `arc_current` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `arc_voltage` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `arc_length_correction` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `pulse_peak_current` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `pulse_base_current` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `pulse_frequency` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `pulse_peak_time` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `contact_tip_to_work_distance` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `arc_length` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `plasma_gas_flow_rate` of [ArcSourceSettingsMixin](deposition.md#arcsourcesettingsmixin), `laser_power` of [LaserSourceSettingsMixin](deposition.md#lasersourcesettingsmixin), `laser_spot_diameter` of [LaserSourceSettingsMixin](deposition.md#lasersourcesettingsmixin), `focus_offset` of [LaserSourceSettingsMixin](deposition.md#lasersourcesettingsmixin), `laser_pulse_energy` of [LaserSourceSettingsMixin](deposition.md#lasersourcesettingsmixin), `laser_pulse_duration` of [LaserSourceSettingsMixin](deposition.md#lasersourcesettingsmixin), `laser_pulse_frequency` of [LaserSourceSettingsMixin](deposition.md#lasersourcesettingsmixin), `accelerating_voltage` of [ElectronBeamSettingsMixin](deposition.md#electronbeamsettingsmixin), `beam_current` of [ElectronBeamSettingsMixin](deposition.md#electronbeamsettingsmixin), `beam_spot_diameter` of [ElectronBeamSettingsMixin](deposition.md#electronbeamsettingsmixin), `beam_deflection_frequency` of [ElectronBeamSettingsMixin](deposition.md#electronbeamsettingsmixin), `chamber_pressure` of [ElectronBeamSettingsMixin](deposition.md#electronbeamsettingsmixin), `slice_thickness_after_machining` of [HybridBuildSchedule](deposition.md#hybridbuildschedule), `machining_allowance` of [HybridBuildSchedule](deposition.md#hybridbuildschedule), `removed_stock` of [HybridBuildSchedule](deposition.md#hybridbuildschedule), `nozzle_temperature` of [MaterialExtrusionProcedure](deposition.md#materialextrusionprocedure), `nozzle_diameter` of [MaterialExtrusionProcedure](deposition.md#materialextrusionprocedure), `extrusion_multiplier` of [MaterialExtrusionProcedure](deposition.md#materialextrusionprocedure), `part_cooling_fan` of [MaterialExtrusionProcedure](deposition.md#materialextrusionprocedure), `recoater_speed` of [PowderBedSettingsMixin](deposition.md#powderbedsettingsmixin), `powder_dosing_factor` of [PowderBedSettingsMixin](deposition.md#powderbedsettingsmixin), `build_platform_temperature` of [PowderBedSettingsMixin](deposition.md#powderbedsettingsmixin), `scan_field_size` of [PowderBedSettingsMixin](deposition.md#powderbedsettingsmixin), `initial_scan_rotation` of [PowderBedSettingsMixin](deposition.md#powderbedsettingsmixin), `gas_flow_velocity` of [PowderBedSettingsMixin](deposition.md#powderbedsettingsmixin), `support_height` of [SupportSpecification](deposition.md#supportspecification), `support_spacing` of [SupportSpecification](deposition.md#supportspecification), `support_contact_diameter` of [SupportSpecification](deposition.md#supportspecification), `shielding_gas_flow_rate` of [AtmosphereSettingsMixin](deposition.md#atmospheresettingsmixin), `gas_purity` of [AtmosphereSettingsMixin](deposition.md#atmospheresettingsmixin), `gas_postflow_time` of [AtmosphereSettingsMixin](deposition.md#atmospheresettingsmixin), `oxygen_limit` of [AtmosphereSettingsMixin](deposition.md#atmospheresettingsmixin), `moisture_limit` of [AtmosphereSettingsMixin](deposition.md#atmospheresettingsmixin), `gas_supply_pressure` of [AtmosphereSettingsMixin](deposition.md#atmospheresettingsmixin), `interpass_temperature` of [ThermalManagementSettingsMixin](deposition.md#thermalmanagementsettingsmixin), `interlayer_dwell_time` of [ThermalManagementSettingsMixin](deposition.md#thermalmanagementsettingsmixin), `preheat_temperature` of [ThermalManagementSettingsMixin](deposition.md#thermalmanagementsettingsmixin), `coolant_temperature` of [ThermalManagementSettingsMixin](deposition.md#thermalmanagementsettingsmixin), `wire_feed_speed` of [WireFeedSettingsMixin](deposition.md#wirefeedsettingsmixin), `wire_feed_angle` of [WireFeedSettingsMixin](deposition.md#wirefeedsettingsmixin), `wire_tip_position` of [WireFeedSettingsMixin](deposition.md#wirefeedsettingsmixin), `powder_feed_rate` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin), `powder_feeder_setpoint` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin), `carrier_gas_flow_rate` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin), `secondary_gas_flow_rate` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin), `optics_protection_gas_flow_rate` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin), `working_distance` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin), `powder_focus_offset` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin), `powder_spot_diameter` of [PowderFeedSettingsMixin](deposition.md#powderfeedsettingsmixin), `precursor_relative_density` of [FoamProductionProcedure](processing.md#foamproductionprocedure), `blowing_agent_content` of [FoamProductionProcedure](processing.md#foamproductionprocedure), `foaming_temperature` of [FoamProductionProcedure](processing.md#foamproductionprocedure), `foaming_time` of [FoamProductionProcedure](processing.md#foamproductionprocedure), `billet_preheat_temperature` of [CoExtrusionProcedure](processing.md#coextrusionprocedure), `billet_preheat_time` of [CoExtrusionProcedure](processing.md#coextrusionprocedure), `tool_temperature` of [CoExtrusionProcedure](processing.md#coextrusionprocedure), `container_temperature` of [CoExtrusionProcedure](processing.md#coextrusionprocedure), `ram_speed` of [CoExtrusionProcedure](processing.md#coextrusionprocedure), `extrusion_ratio` of [CoExtrusionProcedure](processing.md#coextrusionprocedure), `reinforcement_content` of [CoExtrusionProcedure](processing.md#coextrusionprocedure), `forming_temperature` of [HotFormingProcedure](processing.md#hotformingprocedure), `maximum_forming_force` of [HotFormingProcedure](processing.md#hotformingprocedure), `transfer_time` of [HotFormingProcedure](processing.md#hotformingprocedure), `workpiece_temperature_at_start` of [MachiningProcedure](processing.md#machiningprocedure), `coolant_flow_rate` of [GrindingProcedure](processing.md#grindingprocedure), `coolant_jet_speed` of [GrindingProcedure](processing.md#grindingprocedure), `dressing_depth` of [DressingSpecification](processing.md#dressingspecification), `dressing_feed_speed` of [DressingSpecification](processing.md#dressingspecification), `dressing_speed` of [DressingSpecification](processing.md#dressingspecification), `tool_diameter` of [CuttingTool](processing.md#cuttingtool), `measured_edge_radius` of [CuttingTool](processing.md#cuttingtool), `tool_bending_stiffness` of [CuttingTool](processing.md#cuttingtool), `debinding_temperature` of [DebindingSinteringProcedure](processing.md#debindingsinteringprocedure), `expected_shrinkage` of [DebindingSinteringProcedure](processing.md#debindingsinteringprocedure), `mould_rotation_speed` of [CentrifugalCastingProcedure](processing.md#centrifugalcastingprocedure), `pouring_temperature` of [CentrifugalCastingProcedure](processing.md#centrifugalcastingprocedure), `mould_preheat_temperature` of [CentrifugalCastingProcedure](processing.md#centrifugalcastingprocedure), `pouring_time` of [CentrifugalCastingProcedure](processing.md#centrifugalcastingprocedure), `mixing_ratio` of [CentrifugalCastingProcedure](processing.md#centrifugalcastingprocedure), `sintered_density` of [PowderMetallurgyProcedure](processing.md#powdermetallurgyprocedure), `sintering_temperature` of [PowderMetallurgyProcedure](processing.md#powdermetallurgyprocedure), `sintering_time` of [PowderMetallurgyProcedure](processing.md#powdermetallurgyprocedure), `sintering_pressure` of [PowderMetallurgyProcedure](processing.md#powdermetallurgyprocedure), `impact_velocity` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `peening_distance` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `peening_intensity` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `peening_coverage` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `rolling_pressure` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `rolling_speed` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `rolling_feed` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `target_roughness` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `coating_thickness` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `treatment_duration` of [SurfaceTreatmentProcedure](processing.md#surfacetreatmentprocedure), `case_hardening_depth` of [CaseHardeningSpecification](processing.md#casehardeningspecification), `case_depth_threshold_hardness` of [CaseHardeningSpecification](processing.md#casehardeningspecification), `target_surface_hardness` of [CaseHardeningSpecification](processing.md#casehardeningspecification), `mixing_ratio` of [FeedstockPreparationProcedure](processing.md#feedstockpreparationprocedure), `rotation_speed` of [FeedstockPreparationProcedure](processing.md#feedstockpreparationprocedure), `treatment_duration` of [FeedstockPreparationProcedure](processing.md#feedstockpreparationprocedure), `treatment_temperature` of [FeedstockPreparationProcedure](processing.md#feedstockpreparationprocedure), `retained_size_fraction` of [FeedstockPreparationProcedure](processing.md#feedstockpreparationprocedure), `material_removed` of [SpecimenPreparationProcedure](processing.md#specimenpreparationprocedure), `etching_time` of [SpecimenPreparationProcedure](processing.md#specimenpreparationprocedure), `electrolytic_voltage` of [SpecimenPreparationProcedure](processing.md#specimenpreparationprocedure), `target_temperature` of [HeatTreatmentSegment](processing.md#heattreatmentsegment), `temperature_change_rate` of [HeatTreatmentSegment](processing.md#heattreatmentsegment), `holding_time` of [HeatTreatmentSegment](processing.md#heattreatmentsegment), `has_quantitative_attribute` of [ProcessMonitoring](monitoring.md#processmonitoring), `viewing_angle` of [SensorConfiguration](monitoring.md#sensorconfiguration), `sensor_distance` of [SensorConfiguration](monitoring.md#sensorconfiguration), `sampling_rate` of [SensorConfiguration](monitoring.md#sensorconfiguration), `exposure_time` of [SensorConfiguration](monitoring.md#sensorconfiguration), `pixel_size` of [SensorConfiguration](monitoring.md#sensorconfiguration), `spectral_band` of [SensorConfiguration](monitoring.md#sensorconfiguration), `emissivity` of [SensorConfiguration](monitoring.md#sensorconfiguration), `measuring_range` of [SensorConfiguration](monitoring.md#sensorconfiguration), `profile_spacing` of [SensorConfiguration](monitoring.md#sensorconfiguration), `control_limit` of [StatisticalMonitoring](monitoring.md#statisticalmonitoring), `has_quantitative_attribute` of [ServiceMonitoring](monitoring.md#servicemonitoring), `projection_wavelength` of [FringeProjectionSettings](monitoring.md#fringeprojectionsettings), `triangulation_angle` of [FringeProjectionSettings](monitoring.md#fringeprojectionsettings), `test_rate` of [TensileTestSettingsMixin](characterization.md#tensiletestsettingsmixin), `test_temperature` of [TensileTestSettingsMixin](characterization.md#tensiletestsettingsmixin), `extensometer_gauge_length` of [TensileTestProcedure](characterization.md#tensiletestprocedure), `original_gauge_length` of [TensileTestProcedure](characterization.md#tensiletestprocedure), `laboratory_temperature` of [Characterization](characterization.md#characterization), `has_quantitative_attribute` of [Characterization](characterization.md#characterization), `lubricant_quantity` of [TribologicalTestProcedure](characterization.md#tribologicaltestprocedure), `test_chamber_pressure` of [TribologicalTestProcedure](characterization.md#tribologicaltestprocedure), `stage_load` of [LoadStage](characterization.md#loadstage), `stage_speed` of [LoadStage](characterization.md#loadstage), `stage_duration` of [LoadStage](characterization.md#loadstage), `test_force` of [HardnessTestProcedure](characterization.md#hardnesstestprocedure), `dwell_time` of [HardnessTestProcedure](characterization.md#hardnesstestprocedure), `indent_spacing` of [HardnessTestProcedure](characterization.md#hardnesstestprocedure), `load_ratio` of [FatigueTestProcedure](characterization.md#fatiguetestprocedure), `test_frequency` of [FatigueTestProcedure](characterization.md#fatiguetestprocedure), `stress_amplitude` of [FatigueTestProcedure](characterization.md#fatiguetestprocedure), `initial_crack_length` of [FatigueTestProcedure](characterization.md#fatiguetestprocedure), `accelerating_voltage` of [MicroscopyProcedure](characterization.md#microscopyprocedure), `sem_working_distance` of [MicroscopyProcedure](characterization.md#microscopyprocedure), `probe_current` of [MicroscopyProcedure](characterization.md#microscopyprocedure), `magnification` of [MicroscopyProcedure](characterization.md#microscopyprocedure), `ebsd_step_size` of [MicroscopyProcedure](characterization.md#microscopyprocedure), `ebsd_scan_area` of [MicroscopyProcedure](characterization.md#microscopyprocedure), `grain_boundary_threshold` of [MicroscopyProcedure](characterization.md#microscopyprocedure), `tube_voltage` of [DiffractionProcedure](characterization.md#diffractionprocedure), `tube_current` of [DiffractionProcedure](characterization.md#diffractionprocedure), `scan_range_2theta` of [DiffractionProcedure](characterization.md#diffractionprocedure), `step_width` of [DiffractionProcedure](characterization.md#diffractionprocedure), `counting_time` of [DiffractionProcedure](characterization.md#diffractionprocedure), `beam_spot_size` of [DiffractionProcedure](characterization.md#diffractionprocedure), `irradiated_area` of [DiffractionProcedure](characterization.md#diffractionprocedure), `voxel_size` of [ComputedTomographyProcedure](characterization.md#computedtomographyprocedure), `tube_voltage` of [ComputedTomographyProcedure](characterization.md#computedtomographyprocedure), `detection_threshold` of [ComputedTomographyProcedure](characterization.md#computedtomographyprocedure), `inspected_volume` of [ComputedTomographyProcedure](characterization.md#computedtomographyprocedure), `focal_spot_size` of [ComputedTomographyProcedure](characterization.md#computedtomographyprocedure), `surrounding_material_thickness` of [ComputedTomographyProcedure](characterization.md#computedtomographyprocedure), `workpiece_temperature_at_measurement` of [HotMeasurementConditions](characterization.md#hotmeasurementconditions), `time_after_previous_step` of [HotMeasurementConditions](characterization.md#hotmeasurementconditions), `emissivity` of [HotMeasurementConditions](characterization.md#hotmeasurementconditions), `information_depth` of [ResidualStressResult](characterization.md#residualstressresult), `prior_stress_amplitude` of [ResidualStressResult](characterization.md#residualstressresult), `fixed_diffraction_angle` of [EnergyDispersiveDiffractionSettings](characterization.md#energydispersivediffractionsettings), `detector_dead_time` of [EnergyDispersiveDiffractionSettings](characterization.md#energydispersivediffractionsettings), `hole_diameter` of [HoleDrillingProcedure](characterization.md#holedrillingprocedure), `ion_beam_voltage` of [RingCoreMillingProcedure](characterization.md#ringcoremillingprocedure), `ion_beam_current` of [RingCoreMillingProcedure](characterization.md#ringcoremillingprocedure), `pillar_diameter` of [RingCoreMillingProcedure](characterization.md#ringcoremillingprocedure), `trench_depth` of [RingCoreMillingProcedure](characterization.md#ringcoremillingprocedure), `test_rate` of [RateSegment](characterization.md#ratesegment), `calibrated_parameters` of [ModelCalibration](simulation.md#modelcalibration), `time_step` of [SimulationProcedure](simulation.md#simulationprocedure), `heat_source_parameters` of [SimulationProcedure](simulation.md#simulationprocedure), `has_quantitative_attribute` of [Simulation](simulation.md#simulation).

From DCAT-AP+ [QuantitativeAttribute](../elements/QuantitativeAttribute.md), among others: `title`, `description`, `type`.

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `value_role` | [ValueRoleEnum](#valueroleenum) | 0..1 |  | Whether the value was specified (setpoint), is nominal (datasheet, design), was measured, or was derived. Absent means specified, which is the normal case for metadata.<br><small>Mappings: related `pmd:PMD_0060009`</small> |
| `lower_bound` | `float` | 0..1 |  | Lower limit of a tolerance, window or range, in the unit of the quantity.<br><small>Mappings: close `m4i:hasMinimumValue`</small> |
| `upper_bound` | `float` | 0..1 |  | Upper limit of a tolerance, window or range, in the unit of the quantity.<br><small>Mappings: close `m4i:hasMaximumValue`</small> |
| `reported_value` | `string` | 0..1 |  | The value and unit exactly as printed in the source, kept next to the normalised value so that unit slips stay checkable.<br><small>Mappings: related `obo:OBI_0002135`</small> |
| `uncertainty` | `float` | 0..1 |  | Standard deviation or stated uncertainty of the value, in the unit of the quantity.<br><small>Mappings: exact `pmd:PMD_0001036`</small> |
| `number_of_values` | `integer` | 0..1 |  | Number of individual values (specimens, indents, images) an aggregated value is based on. |
| `statistic` | [StatisticEnum](#statisticenum) | 0..1 |  | Which statistic the value is (mean, RMS, median, minimum, maximum, single value). |
| `derivation` | [Derivation](#derivation) (inlined) | 0..1 |  | How a derived value was obtained — formula or method, inputs and assumed constants.<br><small>Mappings: broad `pmd:PMD_0025012`</small> |

<details markdown="1">
<summary>Example: <code>Quantity-001.yaml</code></summary>

[`tests/data/valid/Quantity-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Quantity-001.yaml)

```yaml
# A target interpass temperature with a tolerance window (catalogue D40).
title: "interpass temperature"
value: 100
lower_bound: 90
upper_bound: 110
unit: unit:DEG_C
has_quantity_type: quantitykind:Temperature
value_role: specified
```

</details>

Also used in [`CharacterizationDataset-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-002.yaml), [`CharacterizationDataset-uc1-hardness-M1.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc1-hardness-M1.yaml), [`CharacterizationDataset-uc1-tensile-H1.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc1-tensile-H1.yaml), [`DEDDeposition-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-002.yaml), [`DeviceConfiguration-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DeviceConfiguration-001.yaml) and 26 more.

## Parts of records

Records without an IRI of their own. They are written in place, inside the record that holds them.

### LocationInPart

class_uri `dp_mse:LocationInPart` · [schema reference](../elements/LocationInPart.md)

Where in the workpiece a specimen or measurement was taken. The coordinate frame (build direction, travel direction) is defined per workpiece; see the design note.

Held by: `extraction_location` of [Specimen](#specimen), `zone_location` of [JoiningZone](#joiningzone), `sensor_location` of [IntegratedSensor](#integratedsensor), `sensor_position` of [SensorConfiguration](monitoring.md#sensorconfiguration).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `region_label` | `string` | 0..1 |  | Region name as used in the lab's cut plan (e.g. "middle", "MB", "1#"). |
| `height_above_substrate` | [Quantity](#quantity) (inlined) | 0..* | `mm` | Height of the location above the substrate surface, along the build direction.<br><small>Mappings: close `pmd:PMD_0000141`</small> |
| `position_along_path` | [Quantity](#quantity) (inlined) | 0..* | `mm` | Distance from the start of the deposition path (begin, middle and end effects).<br><small>Mappings: close `pmd:PMD_0000141`</small> |
| `description` | `string` | 0..1 |  | This slot is described in more detail within the class in which it is used. |
| `distance_from_side` | [Quantity](#quantity) (inlined) | 0..* | `mm` | Distance from a side face of the workpiece, along the step-over direction.<br><small>Mappings: close `pmd:PMD_0000141`</small> |
| `layer_range` | `string` | 0..1 |  | Layers covered by the location (e.g. "1–5", "26–30").<br><small>Mappings: broad `obo:BFO_0000024`</small> |
| `zone_class` | [ZoneClassEnum](#zoneclassenum) | 0..1 |  | Position relative to transient zones (start transient, steady state, end transient, first layers). |
| `material_zone_label` | `string` | 0..1 |  | Material zone of a multi-material part at the location (e.g. "IN625 region", "interface", "transition zone"). |
| `microstructural_zone` | [MicrostructuralZoneEnum](#microstructuralzoneenum) | 0..1 |  | Microstructural zone of a measurement point (layer centre, heat-affected band, interface, overlap zone).<br><small>Mappings: related `pmd:PMD_0000857`</small> |

<details markdown="1">
<summary>Example: <code>LocationInPart-001.yaml</code></summary>

[`tests/data/valid/LocationInPart-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/LocationInPart-001.yaml)

```yaml
# Top of the wall, near the end of the deposition path.
region_label: "top end"
height_above_substrate:
  - {value: 62, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
position_along_path:
  - {value: 190, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
description: "Measured from the arc start of layer 1 (x = 0 in the CNC program)."
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml), [`Specimen-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Specimen-001.yaml), [`Workpiece-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Workpiece-002.yaml).

### Derivation

class_uri `dp_mse:Derivation` · [schema reference](../elements/Derivation.md)

Inlined record of how a derived value was obtained.

<small>Mappings: close `pmd:PMD_0025012`</small>

Held by: `derivation` of [Quantity](#quantity), `gradient_design_basis` of [MultiMaterialDesignMixin](deposition.md#multimaterialdesignmixin).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `derivation_method` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..1 |  | Identifier of the formula, rule, model or simulation used, from a controlled list (e.g. "line energy ηUI/v", "volume energy density P/(v·h·t)"). |
| `validation_reference` | `string` | 0..1 |  | Direct measurement against which a derived or estimated value was validated, with the deviation found. |
| `derivation_input` | [Quantity](#quantity) (inlined) | 0..* |  | A value used as input of the derivation (e.g. the measured track width in an energy density).<br><small>Mappings: broad `obo:OBI_0000293`</small> |
| `assumed_constant` | [Quantity](#quantity) (inlined) | 0..* |  | A constant assumed in the derivation, such as an arc efficiency or an emissivity. |
| `dataset_fusion` | [DatasetFusion](#datasetfusion) (inlined) | 0..1 |  | How a measured dataset was fused from several measurements. |

Used in [`DEDDeposition-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-002.yaml).

### ChemicalComposition

class_uri `dp_mse:ChemicalComposition` · [schema reference](../elements/ChemicalComposition.md)

One element and its fraction, with basis, qualifier and source. A list of these describes a composition.

<small>Mappings: close `pmd:PMD_0025002`</small>

Held by: `chemical_composition` of [Material](#material).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `element` | [ChemicalElementEnum](#chemicalelementenum) | 0..1 |  | The chemical element (or a named compound such as an oxide) the fraction refers to.<br><small>Mappings: broad `pmd:PMD_0020140`</small> |
| `fraction` | [Quantity](#quantity) (inlined) | 0..* |  | The amount of the element as fraction of the whole, with unit (wt%, at%, vol%, ppm).<br><small>Mappings: close `pmd:PMD_0025997`</small> |
| `composition_basis` | [CompositionBasisEnum](#compositionbasisenum) | 0..1 |  | Whether the fraction is by mass, by atoms, by volume or by moles.<br><small>Mappings: related `pmd:PMD_0020102`</small> |
| `fraction_qualifier` | [FractionQualifierEnum](#fractionqualifierenum) | 0..1 |  | Qualifier of the stated value (exact, maximum, minimum, balance, range). |
| `composition_source` | [CompositionSourceEnum](#compositionsourceenum) | 0..1 |  | Where the composition comes from (certificate, specification, nominal, measured, designed). |
| `compound_formula` | `string` | 0..1 |  | A named compound (e.g. an oxide such as Al2O3, or a carbide) that the fraction refers to, instead of a single element. Give either element or compound_formula. |

Used in [`Material-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Material-002.yaml).

### ProcessEvent

class_uri `dp_mse:ProcessEvent` · [schema reference](../elements/ProcessEvent.md)

An event, intervention or data-quality annotation during an activity, with time and/or layer and position.

<small>Mappings: broad `obo:BFO_0000035`</small>

Held by: `process_events` of [DEDDeposition](deposition.md#deddeposition), `data_quality_annotations` of [ProcessMonitoring](monitoring.md#processmonitoring), `raised_alarms` of [StatisticalMonitoring](monitoring.md#statisticalmonitoring).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `event_type` | [EventTypeEnum](#eventtypeenum) | 0..1 |  | Kind of event (abort, pause, parameter change, Z correction, operator decision, tool or powder change, sensor failure, data excluded, monitoring alarm). |
| `event_time` | `datetime` | 0..1 |  | When the event happened.<br><small>Mappings: broad `obo:BFO_0000203`</small> |
| `at_layer` | `integer` | 0..1 |  | Layer number at which the event happened (e.g. the layer at which a build was halted).<br><small>Mappings: broad `obo:BFO_0000024`</small> |
| `at_position` | [Quantity](#quantity) (inlined) | 0..* | `mm` | Position along the deposition path at which the event happened.<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `affected_setting` | `string` | 0..1 |  | The setting or signal the event changed or invalidated (slot name). |

Used in [`DEDDeposition-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-002.yaml), [`ProcessMonitoring-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoring-002.yaml).

### CellularArchitecture

class_uri `dp_mse:CellularArchitecture` · [schema reference](../elements/CellularArchitecture.md)

The designed cellular architecture of a lattice workpiece or design (inlined); all values are nominal (value role nominal or specified).

Held by: `cellular_architecture` of [Workpiece](#workpiece), `cellular_architecture` of [PBFProcedure](deposition.md#pbfprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `unit_cell_type` | [UnitCellTypeEnum](#unitcelltypeenum) | 0..1 |  | Type of unit cell (BCC, FCC, dodecahedron, diamond, gyroid, Schwarz primitive, honeycomb-like), with sheet or skeletal variant for TPMS. |
| `unit_cell_size` | [Quantity](#quantity) (inlined) | 0..* | `mm` | Edge length of the unit cell.<br><small>Mappings: broad `pmd:PMD_0040001`</small> |
| `design_volume_fraction` | [Quantity](#quantity) (inlined) | 0..* | `%` | Designed solid volume fraction (relative density); the designed porosity is its complement.<br><small>Mappings: close `pmd:PMD_0020104`</small> |
| `nominal_strut_thickness` | [Quantity](#quantity) (inlined) | 0..* | `um` | Designed strut diameter or sheet wall thickness.<br><small>Mappings: broad `pmd:PMD_0050153`</small> |
| `nominal_pore_size` | [Quantity](#quantity) (inlined) | 0..* | `um` | Designed pore size (with its definition, e.g. largest inscribed sphere).<br><small>Mappings: broad `pmd:PMD_0050051`</small> |
| `cell_tessellation` | [TessellationEnum](#tessellationenum) | 0..1 |  | How cells fill the part (periodic, conformal to the outer geometry, stochastic such as Voronoi). |
| `skin_thickness` | [Quantity](#quantity) (inlined) | 0..* | `mm` | Thickness of face sheets or a solid skin closing the lattice.<br><small>Mappings: broad `pmd:PMD_0050153`</small> |
| `relative_density_gradient` | [Document](../elements/Document.md) (inlined) | 0..1 |  | How the design volume fraction varies (e.g. linear in height, per cell layer, radial zones, dense-in / dense-out). |
| `architecture_design_software` | `string` | 0..1 |  | Software and method that generated the architecture (CAD, implicit TPMS functions, voxel method), with version.<br><small>Mappings: close `obo:IAO_0000010`</small> |

### JoiningZone

class_uri `dp_mse:JoiningZone` · [schema reference](../elements/JoiningZone.md)

The joining zone of a hybrid workpiece as a region of its own, inlined in the Workpiece.

Held by: `joining_zones` of [Workpiece](#workpiece).

```mermaid
classDiagram
  direction LR
  JoiningZone --> "*" Material : joined_materials
  JoiningZone *-- "0..1" LocationInPart : zone_location
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `joined_materials` | [Material](#material) (ref.) | 0..* |  | The materials on both sides of the joining zone.<br><small>Mappings: related `obo:OBI_0000293`</small> |
| `joining_method` | [JoiningMethodEnum](#joiningmethodenum) | 0..1 |  | How the zone was formed (friction welding, plasma-transferred-arc deposition welding, laser hot-wire cladding, co-extrusion, casting, joining during forging).<br><small>Mappings: broad `pmd:PMD_0000806`</small> |
| `bond_type` | [BondTypeEnum](#bondtypeenum) | 0..1 |  | Bonding mechanism found (metallurgical, form fit, force fit), with the evidence. |
| `zone_location` | [LocationInPart](#locationinpart) (inlined) | 0..1 |  | Position and extent of the joining zone in the workpiece frame.<br><small>Mappings: related `obo:RO_0001025`</small> |
| `functional_region_materials` | `string` | 0..1 |  | Which material forms which functional region of the part (e.g. tooth flank, raceway, core), with layer thickness. |

Used in [`Workpiece-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Workpiece-002.yaml).

### WorkpieceFrame

class_uri `dp_mse:WorkpieceFrame` · [schema reference](../elements/WorkpieceFrame.md)

Inlined coordinate frame of a workpiece.

Held by: `workpiece_frame` of [Workpiece](#workpiece).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `build_direction` | [AxisEnum](#axisenum) | 0..1 |  | Axis of the workpiece frame along which layers are stacked. |
| `travel_direction` | [AxisEnum](#axisenum) | 0..1 |  | Axis along which the heat source travels (scan direction). |
| `step_over_direction` | [AxisEnum](#axisenum) | 0..1 |  | Axis perpendicular to build and travel direction (direction of hatch steps, wall thickness). |
| `frame_origin` | `string` | 0..1 |  | Where the origin lies (e.g. substrate surface at the path start). |
| `frame_definition_method` | [FrameMethodEnum](#framemethodenum) | 0..1 |  | How the frame was set (machine axes, fixture, measured base plane). |

Used in [`Workpiece-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Workpiece-002.yaml).

### TopographyCalibration

class_uri `dp_mse:TopographyCalibration` · [schema reference](../elements/TopographyCalibration.md)

Inlined calibration record of an areal surface-topography instrument, held by CalibrationMixin. Date, method and certificate reuse the CalibrationMixin terms.

<small>Mappings: related `pmd:PMD_0001039`</small>

Held by: `topography_calibration` of [CalibrationMixin](#calibrationmixin).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `material_measure` | `string` | 0..1 |  | Material measure used for calibration (type after ISO 25178-70, e.g. flat, star, cross grating, irregular; or an Rk material measure after ISO 13565-2), with its identifier and calibration certificate.<br><small>Mappings: related `pmd:PMD_0000543`</small> |
| `metrological_characteristics` | [Quantity](#quantity) (inlined) | 0..* |  | Values of the metrological characteristics after ISO 25178-600 (measurement noise, flatness deviation, amplification coefficients and linearity deviations of x, y and z, x–y mapping deviation, topographic spatial resolution), each with its material measure. |

### DatasetFusion

class_uri `dp_mse:DatasetFusion` · [schema reference](../elements/DatasetFusion.md)

Inlined record of how a measured dataset was fused from several measurements, held by Derivation. The method itself reuses derivation_method.

Held by: `dataset_fusion` of [Derivation](#derivation).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `source_datasets` | [Dataset](../elements/Dataset.md) (ref.) | 0..* |  | Datasets merged into the result (single views, sensors, resolutions, a thermal image). |
| `fusion_kind` | `string` | 0..1 |  | Kind of fusion (complementary for different regions or scales, competitive for repeated data of one region, cooperative when only the combination gives the result, e.g. temperature on geometry). |
| `registration_procedure` | `string` | 0..1 |  | How the datasets were brought into one frame (global alignment from machine positions, CAD or features; refinement such as ICP; kind of transformation). |
| `registration_residual` | [Quantity](#quantity) (inlined) | 0..* | `um` | Remaining deviation after registration (e.g. RMS distance in the overlaps).<br><small>Mappings: related `pmd:PMD_0001036`</small> |
| `overlap_rule` | `string` | 0..1 |  | Which data are kept, or how they are weighted, where datasets overlap (best modulation, finer resolution, mean). |

### DesignFactor

class_uri `dp_mse:DesignFactor` · [schema reference](../elements/DesignFactor.md)

One varied setting of an experimental design, with its levels.

Held by: `design_factors` of [ExperimentalDesign](#experimentaldesign).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `factor_setting` | `string` | 0..1 |  | The varied setting, as slot name or attribute type (e.g. "travel_speed", "dp_mse_vocab:line_energy"). |
| `factor_levels` | [Quantity](#quantity) (inlined) | 0..* |  | Numeric levels of the factor, each with unit. |
| `factor_level_labels` | `string` | 0..* |  | Levels of a categorical factor (e.g. "CMT", "CMT+P"), or labels of the numeric levels. |

Used in [`ExperimentalDesign-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ExperimentalDesign-001.yaml).

## Setting bundles (mixins)

Slots shared by several classes. A mixin is never written on its own: its slots appear on the classes that use it.

### ProcessStepMixin

[schema reference](../elements/ProcessStepMixin.md)

The recurring description every activity in this profile shares, after the metadata4ing processing-step pattern: what kind (rdf_type/type), when, with which machine, tools and configuration, following which procedure, with which inputs and outputs, as part of and before which other steps. Kind, plan, inputs, outputs and parts come from DCAT-AP+ Activity.

<small>Mappings: close `m4i:ProcessingStep`, `obo:COB_0000082`</small>

Used by: [ManufacturingProcess](#manufacturingprocess), [ProcessMonitoring](monitoring.md#processmonitoring), [ServiceMonitoring](monitoring.md#servicemonitoring), [Characterization](characterization.md#characterization), [Simulation](simulation.md#simulation).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `started_at_time` | `datetime` | 0..1 |  | When the activity started (date, time and time zone).<br><small>Mappings: exact `schema:startTime`; broad `obo:BFO_0000203`</small> |
| `ended_at_time` | `datetime` | 0..1 |  | When the activity ended (date, time and time zone).<br><small>Mappings: exact `schema:endTime`; broad `obo:BFO_0000203`</small> |
| `precedes` | [Activity](../elements/Activity.md) (ref.) | 0..* |  | An activity that started after this one ended, within the same process chain. Gives the order of steps; use had_input_activity when the later step also uses an output of this one.<br><small>Mappings: exact `obo:BFO_0000063`; close `BFO:0000063`</small> |
| `used_machine` | [Machine](#machine) (ref.) | 0..* rec. |  | A machine or instrument from the machine pool that carried out the activity.<br><small>Mappings: close `m4i:hasEmployedTool`; broad `obo:RO_0000057`</small> |
| `used_tool` | [Tool](#tool) (ref.) | 0..* rec. |  | A tool from the tool list (torch, nozzle, contact tip, indenter, extensometer, grips, ...).<br><small>Mappings: exact `m4i:hasEmployedTool`; broad `obo:RO_0000057`</small> |
| `uses_configuration` | [DeviceConfiguration](#deviceconfiguration) (inlined) | 0..* |  | The configuration of a machine or tool as used in this run. Always a run-specific node that is based_on a standard configuration from the registry; it states only the settings that differ and is empty apart from based_on when nothing changed.<br><small>Mappings: exact `m4i:usesConfiguration`; close `pmd:PMD_0060006`</small> |
| `machine_condition` | `string` | 0..1 |  | State of the machine at the time of the run (last maintenance or recalibration, last acceptance build and its result, known faults). |

### TemplateMixin

[schema reference](../elements/TemplateMixin.md)

Makes a plan reusable: it gets an IRI, a version and a status, and it can be based_on another template. Templates live in the registry. A run always carries its own plan or configuration node that is based_on a template and states only the settings that differ (none, if nothing changed).

<small>Mappings: close `obo:IAO_0000104`</small>

Used by: [Procedure](#procedure), [DeviceConfiguration](#deviceconfiguration).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `id` | `uriorcurie` | 1 |  | A slot to provide an URI for an entity within this schema. |
| `record_type` | `string` | 0..1 |  | Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose. |
| `template_version` | `string` | 0..1 |  | Version label of the template. |
| `previous_version` | `string` | 0..1 |  | The previous version of the same template (version history, not a variant). |
| `based_on` | `string` | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `template_status` | [TemplateStatusEnum](#templatestatusenum) | 0..1 |  | Life-cycle status of a template (draft, active, retired). Only active templates should be offered in forms. |
| `document_reference` | [Document](../elements/Document.md) (inlined) | 0..* |  | The human-readable document of the procedure or configuration (PDF, wiki page).<br><small>Mappings: close `obo:IAO_0000310`</small> |
| `has_quantitative_attribute` | [Quantity](#quantity) (inlined) | 0..* rec. |  | The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |
| `has_qualitative_attribute` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* rec. |  | The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity |

### EquipmentMixin

[schema reference](../elements/EquipmentMixin.md)

The identity and normal context of a machine or tool: who made it, which model and serial number, where it stands, what it can do, and the configuration it is normally used with.

> Only facts that stay true across runs. Never put run settings here (design note §4).

Used by: [Machine](#machine), [Tool](#tool).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `manufacturer` | `string` | 0..1 |  | The company that made the machine or tool.<br><small>Mappings: close `obo:OBI_0000304`</small> |
| `model_name` | `string` | 0..1 |  | The manufacturer's model designation.<br><small>Mappings: broad `obo:IAO_0020000`</small> |
| `serial_number` | `string` | 0..1 |  | The manufacturer's serial number of this unit.<br><small>Mappings: broad `obo:IAO_0020000`</small> |
| `located_in` | [Surrounding](../elements/Surrounding.md) (inlined) | 0..1 |  | Where the machine or tool normally is (laboratory, hall).<br><small>Mappings: exact `obo:RO_0001025`</small> |
| `capable_of` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..* |  | Techniques the machine or tool can carry out; used to filter the machine pool in forms.<br><small>Mappings: close `m4i:implementsMethod`, `obo:RO_0000085`</small> |
| `standard_configuration` | [DeviceConfiguration](#deviceconfiguration) (ref.) | 0..1 |  | The configuration a machine or tool is normally used with.<br><small>Mappings: close `pmd:PMD_0060006`</small> |
| `record_type` | `string` | 0..1 |  | Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose. |

### CalibrationMixin

[schema reference](../elements/CalibrationMixin.md)

Calibration record of a device configuration (sensor, powder feeder, scanner).

<small>Mappings: related `pmd:PMD_0001039`</small>

Used by: [IntegratedSensor](#integratedsensor), [SensorConfiguration](monitoring.md#sensorconfiguration).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `calibration_date` | `datetime` | 0..1 |  | When the calibration was done.<br><small>Mappings: broad `obo:BFO_0000203`</small> |
| `calibration_method` | `string` | 0..1 |  | How the device was calibrated (black body, catch test, calibration sphere, reference block).<br><small>Mappings: broad `pmd:PMD_0001039`</small> |
| `calibration_reference` | [Document](../elements/Document.md) (inlined) | 0..1 |  | Calibration certificate, curve or data file.<br><small>Mappings: broad `obo:IAO_0000310`</small> |
| `calibration_accuracy` | [Quantity](#quantity) (inlined) | 0..* |  | Stated accuracy of the calibrated device or transformation.<br><small>Mappings: close `pmd:PMD_0001036`</small> |
| `topography_calibration` | [TopographyCalibration](#topographycalibration) (inlined) | 0..1 |  | Calibration record of an areal surface-topography instrument. |

## Registry

The container for records that are described once and referenced.

### Registry

class_uri `dp_mse:Registry` · [schema reference](../elements/Registry.md)

Container for the shared records: machine pool, tool list, material lots, standard procedures, standard configurations, and the workpieces and process steps that datasets refer to. Not a dcat:Dataset (no generating activity); serialised as plain RDF.

```mermaid
classDiagram
  direction LR
  Registry *-- "*" Machine : machines
  Registry *-- "*" Tool : tools
  Registry *-- "*" Material : materials
  Registry *-- "*" Procedure : procedures
  Registry *-- "*" DeviceConfiguration : device_configurations
  Registry *-- "*" Workpiece : workpieces
  Registry *-- "*" Specimen : specimens
  Registry *-- "*" ManufacturingProcess : process_steps
  Registry *-- "*" ExperimentalDesign : experimental_designs
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `machines` | [Machine](#machine) (inlined) | 0..* |  | The machine pool: machines, instruments and sensors, each described once and referenced by IRI from the process steps. |
| `tools` | [Tool](#tool) (inlined) | 0..* |  | The tool list: tools that can be mounted on machines, each described once and referenced by IRI. |
| `materials` | [Material](#material) (inlined) | 0..* |  | Material lots (wire, powder, substrate plates, inserts) referenced by the process steps. |
| `procedures` | [Procedure](#procedure) (inlined) | 0..* |  | Standard operating procedures and standard parameter sets (templates) that the plans of runs are based_on. |
| `device_configurations` | [DeviceConfiguration](#deviceconfiguration) (inlined) | 0..* |  | Standard configurations of machines and tools that run-specific configurations are based_on. |
| `workpieces` | [Workpiece](#workpiece) (inlined) | 0..* |  | Workpieces and their states (one IRI per material state) that process steps and datasets refer to. |
| `specimens` | [Specimen](#specimen) (inlined) | 0..* |  | Specimens and sections taken from workpieces. |
| `process_steps` | [ManufacturingProcess](#manufacturingprocess) (inlined) | 0..* |  | Manufacturing steps that datasets refer to (is_about_activity) and that link the process chain. |
| `experimental_designs` | [ExperimentalDesign](#experimentaldesign) (inlined) | 0..* |  | Experimental designs that link runs. |

Used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml), [`Registry-uc2-lathe-boring-bar.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc2-lathe-boring-bar.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

## Vocabularies

Enumerations of this module. A slot with an enumeration as range accepts only these values. A term slot (range `DefinedTerm`) with *values:* recommends them but stays open: give `id` and `title` of the term. Every value of an attribute-type vocabulary has the IRI `dp_mse_vocab:<value>`; use it as `type` of a generic attribute.

### AxisEnum

Axis of the workpiece frame along which layers are stacked.

Used by: `build_direction`, `step_over_direction`, `travel_direction`.

| Value | Description |
|---|---|
| `x_axis` | Positive x axis of the workpiece or machine frame. |
| `y_axis` | Positive y axis. |
| `z_axis` | Positive z axis. |
| `negative_x_axis` | Negative x axis. |
| `negative_y_axis` | Negative y axis. |
| `negative_z_axis` | Negative z axis. |
| `other` | Another axis; describe it in frame_origin. |

### BaseOilEnum

Base oil and, for greases, the thickener.

Used by: `base_oil`.

| Value | Description |
|---|---|
| `mineral` | Mineral oil. |
| `pao` | Polyalphaolefin. |
| `pag` | Polyalkylene glycol. |
| `ester` | Synthetic ester. |
| `other` | Another base oil; name it in lubricant_designation. |

### BondTypeEnum

Bonding mechanism found, with the evidence.

Used by: `bond_type`.

| Value | Description |
|---|---|
| `metallurgical` |  |
| `form_fit` |  |
| `force_fit` |  |

### ChemicalElementEnum

Chemical elements by symbol. Named compounds (e.g. oxides) go into compound_formula instead.

Used by: `element`.

<details markdown="1">
<summary>118 values</summary>

`H`, `He`, `Li`, `Be`, `B`, `C`, `N`, `O`, `F`, `Ne`, `Na`, `Mg`, `Al`, `Si`, `P`, `S`, `Cl`, `Ar`, `K`, `Ca`, `Sc`, `Ti`, `V`, `Cr`, `Mn`, `Fe`, `Co`, `Ni`, `Cu`, `Zn`, `Ga`, `Ge`, `As`, `Se`, `Br`, `Kr`, `Rb`, `Sr`, `Y`, `Zr`, `Nb`, `Mo`, `Tc`, `Ru`, `Rh`, `Pd`, `Ag`, `Cd`, `In`, `Sn`, `Sb`, `Te`, `I`, `Xe`, `Cs`, `Ba`, `La`, `Ce`, `Pr`, `Nd`, `Pm`, `Sm`, `Eu`, `Gd`, `Tb`, `Dy`, `Ho`, `Er`, `Tm`, `Yb`, `Lu`, `Hf`, `Ta`, `W`, `Re`, `Os`, `Ir`, `Pt`, `Au`, `Hg`, `Tl`, `Pb`, `Bi`, `Po`, `At`, `Rn`, `Fr`, `Ra`, `Ac`, `Th`, `Pa`, `U`, `Np`, `Pu`, `Am`, `Cm`, `Bk`, `Cf`, `Es`, `Fm`, `Md`, `No`, `Lr`, `Rf`, `Db`, `Sg`, `Bh`, `Hs`, `Mt`, `Ds`, `Rg`, `Cn`, `Nh`, `Fl`, `Mc`, `Lv`, `Ts`, `Og`

</details>

### CompositionBasisEnum

Whether the fraction is by mass, by atoms, by volume or by moles.

Used by: `composition_basis`, `quantification_basis`.

| Value | Description |
|---|---|
| `mass_fraction` | By mass (wt%). |
| `atomic_fraction` | By atoms (at%). |
| `volume_fraction` | By volume (vol%). |
| `molar_fraction` | By amount of substance (mol%). |

### CompositionSourceEnum

Where the composition comes from.

Used by: `composition_source`.

| Value | Description |
|---|---|
| `certificate` | From the inspection certificate of the lot. |
| `specification` | From a standard or material specification. |
| `nominal` | Nominal composition (e.g. catalogue value). |
| `measured` | Measured on the lot or deposit. |
| `designed` | Designed composition of a graded or mixed material. |

### DesignTypeEnum

Type of design.

Used by: `design_type`.

| Value | Description |
|---|---|
| `full_factorial` |  |
| `fractional_factorial` |  |
| `taguchi_orthogonal_array` |  |
| `central_composite` |  |
| `one_factor_at_a_time` |  |
| `screening` |  |

### DeviceKindEnum

Kinds of machines, instruments, sensors and tools: values for the type of a Machine, Tool or IntegratedSensor. The meaning of each value is a dp_MSE vocabulary IRI; the matching PMDco device class is given as a mapping (manifest decision D7).

Used by: `type` of IntegratedSensor, `type` of Machine, `type` of Tool.

<details markdown="1">
<summary>70 values</summary>

| Value | Description | Mappings |
|---|---|---|
| `ded_machine` | A machine that carries out directed energy deposition (energy source, feedstock delivery and motion system). | close `pmd:PMD_0000508` |
| `pbf_machine` | A machine for laser or electron-beam powder bed fusion (beam, scanner, build platform, recoater, chamber). | close `pmd:PMD_0000508` |
| `material_extrusion_printer` | FFF / FDM printer for polymer or metal-filled filament. | close `pmd:PMD_0000991` |
| `recoater` | Blade, brush, roller or rake that spreads each powder layer. | broad `pmd:PMD_0000602` |
| `welding_power_source` | Power source that supplies and controls the arc of an arc process. | broad `pmd:PMD_0001011` |
| `laser_source` | Laser that delivers the beam for a laser process. | broad `pmd:PMD_0000602` |
| `laser_processing_head` | Optics that collimate and focus the beam onto the workpiece, often combined with the powder or wire nozzle. | broad `pmd:PMD_0000602` |
| `wire_feeder` | Device that feeds the filler wire at a set speed. | broad `pmd:PMD_0000602` |
| `welding_torch` | Torch of an arc process (GMAW, GTAW or plasma torch) with gas nozzle and contact tip or electrode. | broad `pmd:PMD_0000602` |
| `powder_feeder` | Device that meters powder into a carrier gas stream. | broad `pmd:PMD_0000602` |
| `powder_nozzle` | Nozzle that delivers the powder stream (and gases) to the melt pool. | broad `pmd:PMD_0000602` |
| `auxiliary_thermal_device` | Device that heats or cools the substrate or part during deposition (cooled plate, heater, air nozzle, fins and fan). | broad `pmd:PMD_0000968` |
| `protective_enclosure` | Chamber, glove box or local shield that keeps the deposition zone under a controlled atmosphere. | broad `pmd:PMD_0000633` |
| `thermocouple` | Thermocouple used to measure temperatures during the process or a test. | exact `pmd:PMD_0000983` |
| `pyrometer` | Non-contact temperature sensor measuring thermal radiation in one or two wavelength bands. | broad `pmd:PMD_0000602` |
| `thermographic_camera` | Camera that images thermal radiation for temperature fields (NIR, SWIR, MWIR). | broad `pmd:PMD_0000602` |
| `process_camera` | Camera that images the melt pool, arc, droplets or plume (visible or near-infrared, coaxial or paraxial). | broad `pmd:PMD_0000602` |
| `profile_scanner` | Laser line scanner, structured-light or triangulation sensor for the geometry of layers and parts. | related `pmd:PMD_0000876` |
| `gas_analyser` | Analyser for O₂ or H₂O content of the build atmosphere. | broad `pmd:PMD_0000602` |
| `electrical_signal_acquisition_system` | Current and voltage sensors with oscilloscope or DAQ for arc signals. | broad `pmd:PMD_0000602` |
| `optical_emission_spectrometer` | Spectrometer recording the optical emission of the process zone or plume. | close `pmd:PMD_0000944` |
| `strain_gauge` | Strain gauge on, or embedded in, the substrate or part; also the rosettes of hole drilling (glued foil or deposited thin film). | broad `pmd:PMD_0000602` |
| `tensile_testing_machine` | Testing machine for tensile tests. | exact `pmd:PMD_0000973` |
| `extensometer` | Device that measures the extension of a gauge length during a test. | exact `pmd:PMD_0000636` |
| `load_cell` | Force transducer of a testing machine. | exact `pmd:PMD_0000820` |
| `hardness_testing_machine` | Testing machine for indentation hardness. | exact `pmd:PMD_0000775` |
| `fatigue_testing_machine` | Testing machine for cyclic loading (servo-hydraulic, resonant, electromechanical). | exact `pmd:PMD_0000637` |
| `dic_system` | Camera system and software for digital image correlation. | broad `pmd:PMD_0000602` |
| `scanning_electron_microscope` | Scanning electron microscope, with detectors for EDS or EBSD. | exact `pmd:PMD_0000922` |
| `optical_microscope` | Light microscope for metallography. | exact `pmd:PMD_0000874` |
| `x_ray_diffractometer` | Diffractometer for phase, texture or residual-stress analysis. | exact `pmd:PMD_0001020` |
| `ct_system` | X-ray computed tomography system. | exact `pmd:PMD_0001022` |
| `tribometer` | Wear and friction testing machine. | close `pmd:PMD_0001009` |
| `surface_profilometer` | Stylus or optical instrument for surface roughness. | exact `pmd:PMD_0000966` |
| `caliper` | Hand-held instrument for specimen dimensions. | exact `pmd:PMD_0000544` |
| `coordinate_measuring_machine` | Tactile or optical coordinate measuring machine. | broad `pmd:PMD_0000602` |
| `composition_analyser` | Instrument for chemical composition (OES, ICP-OES, GDOES, XRF spectrometers; C/S and O/N/H analysers). | broad `pmd:PMD_0000944` |
| `magnetometer` | Instrument for magnetic properties or ferromagnetic phase content (vibrating or spinner magnetometer, Feritscope). | broad `pmd:PMD_0000602` |
| `potentiostat` | Instrument for electrochemical corrosion tests (polarisation, EIS). | broad `pmd:PMD_0000602` |
| `differential_scanning_calorimeter` | Instrument for thermal analysis. | exact `pmd:PMD_0000605` |
| `furnace` | Furnace for heat treatment (tube, muffle, vacuum, resistance). | exact `pmd:PMD_0000655` |
| `cutting_device` | Device for specimen extraction (wire EDM, saw, water jet). | exact `pmd:PMD_0001998` |
| `grinding_machine` | Grinding machine for specimen preparation. | exact `pmd:PMD_0000667` |
| `polishing_machine` | Polishing machine for specimen preparation. | exact `pmd:PMD_0000886` |
| `lathe` | Lathe for turning specimens or parts. | exact `pmd:PMD_0000818` |
| `milling_machine` | Milling machine for machining walls, specimens or substrates. | exact `pmd:PMD_0000859` |
| `powder_mixer` | Tumbler, mixer or ball mill for blending or milling powders. | broad `pmd:PMD_0000602` |
| `sieve_shaker` | Device for sieving powder into size fractions. | broad `pmd:PMD_0000602` |
| `forming_press` | Extrusion or forging press. | close `pmd:PMD_0000648` |
| `induction_heater` | Induction heating unit for workpieces before forming or for hardening. | broad `pmd:PMD_0000968` |
| `component_test_rig` | Test rig for machine elements (bearing rig such as FE8, gear rig, radial-load rig). | broad `pmd:PMD_0000602` |
| `force_dynamometer` | Multi-component dynamometer under the workpiece or fixture, with its natural frequency and threshold. | broad `pmd:PMD_0000820` |
| `machine_integrated_force_sensor` | Strain gauges or piezo elements built into a machine component (spindle slide, fixture), calibrated against a reference force sensor. | broad `pmd:PMD_0000820` |
| `tool_grinder` | CNC tool grinding machine. | broad `pmd:PMD_0000667` |
| `tool_measuring_machine` | Optical or tactile machine measuring the geometry of cutting edges. |  |
| `touch_probe` | Tactile probe in a machine tool, used to align parts and measure shape offsets. |  |
| `twin_disk_test_rig` | Twin-disk machine for rolling–sliding contacts (traction curves, scuffing, model of gear contacts). | related `pmd:PMD_0001009` |
| `optical_tribometer` | Ball- or disk-on-glass tribometer measuring film thickness by thin-film colorimetric interferometry. | related `pmd:PMD_0001009` |
| `precision_balance` | Balance for gravimetric wear, with readability and repeatability. |  |
| `scanning_acoustic_microscope` | Ultrasonic microscope (pulse-echo) for subsurface defects and bonds, with transducer frequency, focal distance and detection limit. | broad `pmd:PMD_0000855` |
| `fringe_projection_system` | Structured-light 3D sensor with a projector and one or more cameras. | broad `pmd:PMD_0000602` |
| `measuring_endoscope` | Rigid or fibre-optic endoscope with structured-light 3D measurement for confined spaces (forming tools, turbine blades). | broad `pmd:PMD_0000602` |
| `focus_variation_microscope` | Optical topography instrument that finds the height of each point from the sharpest focus in a vertical scan. | broad `pmd:PMD_0000966` |
| `confocal_microscope` | Confocal (laser-scanning or spinning-disk) microscope used for areal topography. | broad `pmd:PMD_0000966` |
| `coherence_scanning_interferometer` | White-light interferometer that finds surface heights from the coherence peak during a vertical scan. | broad `pmd:PMD_0000876` |
| `atomic_force_microscope` | Atomic force microscope, here as reference instrument for topography calibration. | exact `pmd:PMD_0000525` |
| `energy_dispersive_detector` | Semiconductor detector resolving photon energy (e.g. LN₂-cooled Ge), with energy resolution and dead time. | broad `pmd:PMD_0000602` |
| `hole_drilling_device` | Device for incremental hole drilling with a high-speed cutter and depth control. | broad `pmd:PMD_0000615` |
| `fib_sem_dual_beam` | Scanning electron microscope with a focused ion beam column for milling. | broad `pmd:PMD_0000624` |
| `deep_rolling_tool` | Hydrostatic or mechanical rolling tool with balls or rollers, mounted on a lathe or machining centre. |  |

</details>

### EnclosureKindEnum

Kind of protective enclosure.

| Value | Description |
|---|---|
| `closed_chamber` |  |
| `glove_box` | Glove box with gas purification. |
| `local_shield` |  |
| `vacuum_chamber` |  |

### EquipmentAttributeTypeEnum

Types for the generic attributes of a Machine, Tool or IntegratedSensor and of their device configurations: technical data and set-up values of the device, not settings of the process. A generic attribute states its type as `type: {id: dp_mse_vocab:&lt;value&gt;}`.

| Value | Description | Kind | Typical unit | Mappings |
|---|---|---|---|---|
| `number_of_axes` | Number of controlled motion axes of the deposition system, including positioner axes. | quantity |  |  |
| `motion_system_kind` | Kind of motion system (articulated robot, gantry, CNC table, hybrid machine) and whether the head or the table moves. | quantity |  |  |
| `positioning_accuracy` | Stated positioning accuracy or repeatability of the motion system. | quantity | mm | related `pmd:PMD_0001036` |
| `maximum_axis_acceleration` | Maximum acceleration of a motion axis, which limits the actual speed at corners and path ends. | quantity | mm/s² |  |
| `laser_source_type` | Kind of laser source (fibre, disc, diode, lamp- or diode-pumped Nd:YAG, CO₂). | quantity |  |  |
| `laser_wavelength` | Emission wavelength of the laser source. | quantity | nm | close `pmd:PMD_0080065` |
| `maximum_laser_power` | Maximum output power of the laser source. | quantity | W | broad `pmd:PMD_0080016` |
| `laser_operation_mode` | Whether the source emits continuously (CW) or in pulses. | quantity |  |  |
| `fibre_core_diameter` | Core diameter of the transport fibre of the laser. | quantity | µm | broad `pmd:PMD_0050051` |
| `beam_parameter_product` | Beam quality of the laser as beam parameter product (or M²). | quantity | mm·mrad | broad `pmd:PMD_0000877` |
| `focal_length` | Focal length of the focusing optics of the processing head. | quantity | mm | broad `pmd:PMD_0040001` |
| `collimator_focal_length` | Focal length of the collimating optics; with the fibre core and the focal length it sets the spot size at focus. | quantity | mm | broad `pmd:PMD_0040001` |
| `powder_feeder_principle` | Feeding principle of the powder feeder (rotating disc, scraper, vibrating, fluidised bed, impeller, screw, multi-cylinder). | quantity |  |  |
| `number_of_hoppers` | Number of independent powder hoppers or feeders that can be used in one build. | quantity |  |  |
| `feeder_resolution` | Smallest settable step of the feeder setpoint, in device units (e.g. 0.01 r/min). | quantity |  |  |
| `nozzle_type` | Kind of powder nozzle (lateral, continuous coaxial, discrete coaxial). | quantity |  |  |
| `number_of_powder_jets` | Number of powder jets of a discrete coaxial nozzle (3, 4, 6). | quantity |  |  |
| `nozzle_orifice_diameter` | Inner diameter of the gas nozzle or of a powder jet. | quantity | mm | broad `pmd:PMD_0050051` |
| `jet_angle` | Angle of the powder jets (or of a lateral nozzle) to the beam axis. | quantity | ° | broad `pmd:PMD_0001035` |
| `nozzle_material` | Material of the nozzle or its tips (copper, ceramic). | quantity |  | related `pmd:PMD_0000000` |
| `power_source_characteristic` | Static characteristic and control of the welding power source (constant voltage, constant current, digitally controlled). | quantity |  |  |
| `enclosure_kind` | Kind of protective enclosure (closed chamber, glove box with gas purification, local shield, vacuum chamber). | quantity |  | broad `pmd:PMD_0000633` |
| `build_volume` | Usable build volume or platform size. | quantity | mm³ (or L × W × H) | broad `pmd:PMD_0020150` |
| `number_of_energy_beams` | Number of lasers or beams that can expose simultaneously. | quantity |  |  |
| `minimum_platform_step` | Smallest step of the build platform (and positioning resolution of the beam). | quantity | µm | broad `pmd:PMD_0040001` |
| `recoater_kind` | Kind of recoater (hard blade, soft blade, brush, roller, rake) and powder supply (dosing piston, hopper). | quantity |  |  |
| `gauge_factor` | Relative change of the electrical resistance of a strain gauge per unit strain. | quantity |  |  |
| `temperature_coefficient_of_resistance` | Relative change of electrical resistance per kelvin at a stated reference temperature. | quantity | 1/K |  |
| `tool_overhang_length` | Length by which a tool, such as a boring bar, projects from its clamping. It governs the stiffness of the set-up, and with it vibration and chatter. | quantity | mm | broad `pmd:PMD_0040001` |

### EventTypeEnum

Kind of event.

Used by: `event_type`.

| Value | Description |
|---|---|
| `abort` |  |
| `pause` |  |
| `parameter_change` |  |
| `z_correction` |  |
| `operator_decision` |  |
| `tool_change` |  |
| `powder_change` |  |
| `sensor_failure` |  |
| `data_excluded` | A segment of the recorded data is excluded from evaluation. |
| `monitoring_alarm` | An alarm raised by statistical monitoring. |

### FeederPrincipleEnum

Feeding principle of the powder feeder.

| Value | Description |
|---|---|
| `rotating_disc` |  |
| `scraper` |  |
| `vibrating` |  |
| `fluidised_bed` |  |
| `impeller` |  |
| `screw` |  |
| `multi_cylinder` |  |

### FeedstockFormEnum

Physical form of the lot.

Used by: `feedstock_form`.

| Value | Description |
|---|---|
| `wire` |  |
| `powder` |  |
| `strip` |  |
| `sheet` |  |
| `plate` |  |
| `bar` |  |
| `insert` |  |

### FractionQualifierEnum

Qualifier of the stated value.

Used by: `fraction_qualifier`.

| Value | Description |
|---|---|
| `exact` | The stated value itself. |
| `maximum` | Upper limit (e.g. "max. 0.03"). |
| `minimum` | Lower limit. |
| `balance` | Remainder ("Bal."). |
| `range` | A range; give lower_bound and upper_bound in the fraction. |

### FrameMethodEnum

How the frame was set.

Used by: `frame_definition_method`.

| Value | Description |
|---|---|
| `machine_axes` |  |
| `fixture` |  |
| `measured_base_plane` |  |

### IntegrationRouteEnum

Ways a sensor gets into or onto a part during its manufacture.

Used by: `integration_route`.

| Value | Description |
|---|---|
| `cast_in` | Sensor placed in the mould and enclosed by the melt (gravity or high-pressure die casting). |
| `inserted_during_build` | Build interrupted, sensor placed into a pocket or onto the last layer, then built over. |
| `applied_to_surface` | Sensor bonded or deposited onto a surface of the part (e.g. a glued foil strain gauge), possibly under a protective layer; exposed to the surroundings. |

### InvestigatedPropertyEnum

Properties whose values a dataset contains: values for investigated_property of a ProcessMonitoring, Characterization or Simulation. They name the property only; the values themselves are the data. The annotation "group" names the topic of each value.

Used by: `investigated_property`.

<details markdown="1">
<summary>133 values</summary>

| Value | Description | Mappings |
|---|---|---|
| `measured_strut_thickness` | Measured strut or wall thickness (mean and distribution, method). | broad `pmd:PMD_0050153` |
| `measured_pore_size` | Measured pore size (mean and distribution, method). | broad `pmd:PMD_0050051` |
| `cell_anisotropy_ratio` | Ratio of cell dimensions in the principal directions. |  |
| `first_maximum_compressive_strength` | First local maximum of the compressive stress–strain curve. | close `mech:MECH_0000067` |
| `plateau_stress` | Mean compressive stress over the plateau strain window (e.g. 20–40 %). | broad `pmd:PMD_0080108` |
| `densification_strain` | Strain at the onset of densification. | broad `pmd:PMD_0080029` |
| `energy_absorption` | Energy absorbed per volume up to a stated strain. | broad `pmd:PMD_0020142` |
| `elastic_gradient` | Slope of the stress–strain curve between two stated stress levels (e.g. σ20 and σ70), the quasi-elastic modulus of a cellular material. | broad `pmd:PMD_0000618` |
| `sound_absorption_coefficient` | Sound absorption coefficient over frequency. | close `pmd:PMD_0000505` |
| `static_flow_resistivity` | Resistance of the porous material to a steady air flow per thickness. |  |
| `strut_tensile_strength` | Tensile strength of individual struts extracted from a foam or lattice. | broad `tto:TTO_0000053` |
| `push_out_bond_strength` | Bond strength from a push-out test over the whole cross-section. | broad `pmd:PMD_0000952` |
| `interface_shear_strength` | Shear strength of the interface from a shear-compression test on segments. | broad `pmd:PMD_0000952` |
| `intermetallic_layer_thickness` | Thickness of intermetallic phases in the joining zone, with the phases identified. | broad `pmd:PMD_0050153` |
| `bearing_fatigue_life` | Number of cycles or hours to failure of a bearing in a component test. | broad `mech:MECH_0000049` |
| `fixture_force` | Force measured between fixture and machine table during machining. | broad `pmd:PMD_0020200` |
| `spindle_power` | Spindle or cutting power, measured or derived from force and cutting speed. |  |
| `tool_deflection` | Deflection of the tool under the process forces, measured or derived from force and tool stiffness (value role derived). |  |
| `heat_partition` | Share of the dissipated power that enters the workpiece (rather than chip and tool), from the temperature rise and mass of the part. |  |
| `specific_grinding_force` | Normal and tangential grinding force per unit width of contact (N/mm). | broad `pmd:PMD_0020200` |
| `burr_formation` | Burr type, size or class along a machined edge, with the classification method. |  |
| `tool_wear` | Wear of the cutting tool (flank wear width, edge rounding, built-up edge; images before and after), with the cleaning before imaging. | related `pmd:PMD_0080134` |
| `mass_loss` | Net mass change of a part by weighing before and after the test. | broad `pmd:PMD_0020133` |
| `planimetric_wear` | Area between the new and the worn profile of a part. | broad `pmd:PMD_0080019` |
| `wear_volume` | Volume of removed material, from scar diameter, profiles or a CAD reconstruction. | broad `pmd:PMD_0020150` |
| `wear_depth` | Depth of the wear track or step. | broad `pmd:PMD_0001046` |
| `specific_wear_coefficient` | Wear volume per normal load and sliding distance (Archard), in mm³/(N·m). | related `pmd:PMD_0080134` |
| `friction_torque` | Friction torque of a bearing, seal or gear stage. |  |
| `lubricant_film_thickness` | Thickness of the lubricant film in the contact (central or minimum), measured by interferometry or calculated. | broad `pmd:PMD_0050153` |
| `film_parameter` | Ratio of film thickness to composite roughness (λ); value role derived, with the inputs. |  |
| `viscosity_ratio` | Ratio of actual to reference kinematic viscosity (κ) in rolling bearings; value role derived. |  |
| `bulk_temperature` | Temperature of a test part below its running surface (e.g. 5 mm by Pt100). | broad `pmd:PMD_0000967` |
| `leakage_mass` | Mass of lubricant leaked through a seal during a test, collected and weighed. | broad `pmd:PMD_0020133` |
| `reverse_pumping_rate` | Rate at which a seal pumps lubricant back to the oil side; value role derived from the pressure gradient. |  |
| `seal_radial_force` | Radial force of a seal lip on the shaft. | broad `pmd:PMD_0020200` |
| `seal_contact_width` | Axial width of the contact between sealing lip and shaft. | broad `pmd:PMD_0050154` |
| `sealing_edge_angle` | Contact angle of the sealing lip on the air or oil side. | related `pmd:PMD_0080095` |
| `arc_current_actual` | Measured arc current (signal and its summaries). | close `pmd:PMD_0080012` |
| `arc_voltage_actual` | Measured arc voltage at stated measuring points. | close `pmd:PMD_0000619` |
| `process_stability_indicator` | Indicators of arc or process stability (short circuits, extinctions, voltage peaks, droplet frequency, probability densities). |  |
| `wire_feed_speed_actual` | Measured wire feed speed. | broad `pmd:PMD_0080011` |
| `machine_position` | Axis or robot positions (and orientation) over time. | related `obo:BFO_0000006` |
| `travel_speed_actual` | Measured travel or beam speed. | broad `pmd:PMD_0080011` |
| `surface_temperature` | Temperature of the deposit or melt-pool surface by pyrometer, IR thermometer or contact thermometer. | close `pmd:PMD_0000967` |
| `thermocouple_temperature` | Temperature at a thermocouple position on the substrate or inside the part. | close `pmd:PMD_0000967` |
| `temperature_field` | Spatially resolved temperature from thermography. | close `pmd:PMD_0080017` |
| `interlayer_cooling_time` | Time actually waited between layers. | close `pmd:PMD_0000143` |
| `layer_geometry_in_situ` | Layer or bead height, width and profiles measured during the build. | broad `pmd:PMD_0020132` |
| `melt_pool_geometry` | Melt-pool width, length, diameter or area from images. | broad `pmd:PMD_0020132` |
| `process_image` | Images of melt pool, droplets, spatter or plume. | close `obo:IAO_0000101` |
| `ctwd_actual` | Measured or estimated contact-tip-to-work distance or torch height. | broad `pmd:PMD_0000141` |
| `atmosphere_gas_content` | O₂ and H₂O content of the build atmosphere. | broad `pmd:PMD_0020104` |
| `shielding_gas_flow_actual` | Measured shielding gas flow. | broad `pmd:PMD_0020226` |
| `optical_emission_signal` | Optical emission spectra or line-to-continuum ratios; acoustic or vibration signals. |  |
| `process_duration` | Measured deposition, cooling and total build times. | close `pmd:PMD_0000143` |
| `cooling_rate_in_situ` | Cooling rate derived from a thermal signal during deposition. | exact `pmd:PMD_0025022` |
| `in_situ_deformation` | Substrate or part deformation and strain during deposition (slope fields, strain gauges, embedded sensors). | broad `pmd:PMD_0080029` |
| `powder_bed_image` | Image or 3D topography of the powder bed after recoating or after exposure, one per layer. | close `obo:IAO_0000101` |
| `powder_bed_anomaly` | Spreading or build anomaly class per layer (recoater hopping, recoater streaking, debris, super-elevation, part failure, incomplete spreading), with the smallest detectable size. |  |
| `powder_mass_flow_actual` | Measured powder mass flow (catch test or flow sensor). | close `pmd:PMD_0080014` |
| `hardness` | Hardness with its scale (Vickers, Rockwell, Knoop, Brinell). | exact `pmd:PMD_0000773` |
| `vickers_hardness` | Vickers hardness. | exact `vto:VTO_0000001` |
| `instrumented_indentation_hardness` | Martens or indentation hardness and modulus from instrumented, nano- or cyclic indentation. | broad `pmd:PMD_0000789` |
| `tensile_strength` | Ultimate tensile strength. | exact `tto:TTO_0000053` |
| `yield_strength` | Yield strength (upper or lower yield strength for discontinuous yielding). | exact `tto:TTO_0000009` |
| `proof_strength_rp02` | 0.2 % proof strength (plastic extension). | exact `tto:TTO_0000047` |
| `elongation_after_fracture` | Percentage elongation after fracture, with the original gauge length. | exact `tto:TTO_0000033` |
| `reduction_of_area` | Percentage reduction of area. | exact `pmd:PMD_0060018` |
| `stress_strain_curve` | Engineering stress–strain curve (raw data file). | close `mech:MECH_0000060` |
| `strain_field` | Full-field strain from DIC or optical flow. | broad `pmd:PMD_0080029` |
| `elastic_modulus` | Young's modulus, with the method of determination. | exact `pmd:PMD_0000618` |
| `fracture_location` | Fracture location (zone, material region) and fracture mode. |  |
| `cycles_to_failure` | Number of cycles to failure or run-out, per specimen. | close `mech:MECH_0000049` |
| `strain_amplitude` | Measured total or plastic strain amplitude (hysteresis). | close `mech:MECH_0000025` |
| `crack_initiation_site` | Crack initiation site and fracture-surface features. | related `pmd:PMD_0020202` |
| `fatigue_strength` | Fatigue limit at a cycle limit, and S–N fit parameters. | close `mech:MECH_0000031` |
| `s_n_curve` | S–N curve of a test series. | exact `mech:MECH_0000038` |
| `crack_growth_rate` | Fatigue crack growth rate da/dN versus ΔK; Paris constants and threshold. | exact `mech:MECH_0000087` |
| `impact_energy` | Absorbed energy of a Charpy impact test. | exact `pmd:PMD_0080139` |
| `compressive_strength` | Ultimate compressive strength and compressive strain. | close `mech:MECH_0000067` |
| `fracture_toughness` | Fracture toughness (also from miniature specimens). | exact `pmd:PMD_0080151` |
| `flexural_strength` | Flexural (bending) strength, e.g. of ceramics. | close `pmd:PMD_0080156` |
| `stress_relaxation` | Stress decay at constant strain. | close `pmd:PMD_0080094` |
| `hot_cracking_susceptibility` | Critical strain or strain rate for hot cracking (CTW test). |  |
| `creep_rupture_time` | Time to rupture in a creep test. | related `pmd:PMD_0000589` |
| `minimum_creep_rate` | Minimum (secondary) creep strain rate. | broad `tto:TTO_0000051` |
| `cutting_force` | Cutting force components in a machining test, by feed direction relative to the build-up direction. | broad `pmd:PMD_0020200` |
| `leak_tightness` | Result of a component leak test (tight / leak rate). |  |
| `heat_transfer_coefficient` | Heat transfer coefficient measured on a component (e.g. a heat exchanger). | exact `pmd:PMD_0080119` |
| `pressure_drop` | Pressure drop of a flow through a component. | broad `pmd:PMD_0000896` |
| `specific_mechanical_energy` | Energy per extruded mass in a paste extrusion test (derived indicator of printability). | broad `pmd:PMD_0020142` |
| `wear_rate` | Wear rate or wear volume. | broad `pmd:PMD_0080134` |
| `friction_coefficient` | Coefficient of friction. | exact `pmd:PMD_0080082` |
| `track_cross_section_geometry` | Width, height, penetration and areas of a track or bead cross-section. | broad `pmd:PMD_0020132` |
| `layer_height_measured` | Measured layer height (state the definition used). | close `pmd:PMD_0080066` |
| `effective_wall_width` | Wall width after machining to a flat wall; waviness. | close `pmd:PMD_0050154` |
| `part_dimensions` | As-built dimensions of the part. | broad `pmd:PMD_0020132` |
| `geometric_deviation` | Deviation of the part from its CAD model. | related `pmd:PMD_0000141` |
| `distortion` | Distortion of substrate and part after the build. | related `pmd:PMD_0080029` |
| `surface_roughness` | Roughness parameters (Ra, Rz) with measuring direction and filter. | broad `pmd:PMD_0020308` |
| `dilution` | Dilution of a track by substrate or previous material, geometric or chemical (state which). | broad `pmd:PMD_0020101` |
| `bulk_composition` | Bulk chemical composition of deposit or feedstock. | exact `pmd:PMD_0000551` |
| `local_composition` | Local composition from EDS, EPMA-WDS points, lines or maps. | close `pmd:PMD_0000551` |
| `inclusion_composition` | Type and composition of inclusions. | broad `pmd:PMD_0000551` |
| `interstitial_content` | O, N and H content. | broad `pmd:PMD_0020102` |
| `internal_defects` | Defects found by volumetric inspection (presence, count, size, location). | broad `pmd:PMD_0020204` |
| `porosity` | Porosity as area or volume fraction, with detection limit. | exact `pmd:PMD_0020005` |
| `pore_statistics` | Pore count, size distribution, equivalent diameter, sphericity, number density; lack-of-fusion length. | broad `pmd:PMD_0000595` |
| `deposition_quality_class` | Visual acceptance class and process stability outcome (collapse, humping, unmelted particles). |  |
| `cracking` | Cracks, delamination and lack of fusion — presence, location, density, mechanism. | broad `pmd:PMD_0020202` |
| `relative_density` | Measured density relative to the fully dense material. | broad `pmd:PMD_0000597` |
| `phase_constitution` | Phases identified (XRD, EBSD), lattice parameters. | related `pmd:PMD_0000857` |
| `phase_fraction` | Fraction of a phase (retained austenite, δ-ferrite, σ, martensite), with method. | broad `pmd:PMD_0020104` |
| `grain_size` | Grain or feature size with definition (EBSD statistics, ASTM number, line intersection). | exact `pmd:PMD_0000142` |
| `crystallographic_texture` | Crystal orientation distribution (IPF maps, pole figures, ODF). | exact `pmd:PMD_0000853` |
| `dendrite_arm_spacing` | Primary or secondary dendrite arm spacing; solidification morphology. | broad `pmd:PMD_0040001` |
| `solidification_time` | Local solidification time derived from dendrite arm spacing with a material constant (value role derived). |  |
| `micrograph` | Optical or electron micrograph with magnification and location. | close `obo:IAO_0000101` |
| `local_misorientation` | Kernel average misorientation and Schmid factor maps. | broad `pmd:PMD_0001035` |
| `heat_affected_band_width` | Width of heat-affected or interlayer bands. | broad `pmd:PMD_0050154` |
| `precipitation_state` | Type, size and distribution of precipitates and nanoscale segregation (SEM, STEM, APT, SANS). | related `pmd:PMD_0060023` |
| `residual_stress` | Residual stress with method, location, direction and depth; each value carries a ResidualStressResult (kind, component, information depth). | broad `pmd:PMD_0080108` |
| `corrosion_behaviour` | Open-circuit potential, polarisation curves, pitting and passivation potentials, impedance fit parameters, corrosion rate. | broad `pmd:PMD_0010000` |
| `oxide_layer_thickness` | Thickness of the surface oxide layer. | broad `pmd:PMD_0050153` |
| `magnetic_susceptibility` | Initial magnetic susceptibility. | exact `pmd:PMD_0080120` |
| `coercivity_and_remanence` | Coercive force, remanent coercive force and saturation remanence. | broad `pmd:PMD_0020312` |
| `thermal_conductivity` | Thermal conductivity. | exact `pmd:PMD_0000978` |
| `phase_transition_temperature` | Phase transition temperatures from thermal analysis (DSC). | broad `pmd:PMD_0000967` |
| `temperature_annotated_geometry` | Point cloud or mesh of a hot workpiece with a temperature for each point (thermal image mapped onto the 3D data). | related `pmd:PMD_0000967` |
| `fitted_form_elements` | Form elements fitted to measured geometry (cylinder diameters and axes, sphere radius), with the residuals of the fit. | broad `pmd:PMD_0020132` |
| `surface_material_zones` | Map of the material per point on a measured surface of a multi-material part, and the line of the joining zone, with the detection method. | related `pmd:PMD_0020309` |
| `diffraction_line_broadening` | Width of a diffraction line (FWHM or integral breadth) as a measure of micro residual stresses and cold work, with the fit function and instrument broadening. |  |
| `residual_stress_relaxation` | Change of residual stress after cyclic or thermal loading, measured on the same specimen. | related `pmd:PMD_0080094` |

</details>

### JoiningMethodEnum

How the zone was formed.

Used by: `joining_method`.

| Value | Description |
|---|---|
| `friction_welding` |  |
| `pta_deposition_welding` | Plasma-transferred-arc deposition welding. |
| `laser_hot_wire_cladding` |  |
| `co_extrusion` |  |
| `casting` |  |
| `joining_during_forging` |  |

### LaserOperationModeEnum

Whether the source emits continuously or in pulses.

| Value | Description |
|---|---|
| `continuous_wave` |  |
| `pulsed` |  |

### LaserSourceTypeEnum

Kind of laser source.

| Value | Description |
|---|---|
| `fibre` |  |
| `disc` |  |
| `diode` |  |
| `lamp_pumped_nd_yag` |  |
| `diode_pumped_nd_yag` |  |
| `co2` | CO2 laser. |

### MaterialAttributeTypeEnum

Types for the generic attributes of a Material lot or a Specimen (powder properties, substrate data, specimen features).

| Value | Description | Kind | Typical unit | Mappings |
|---|---|---|---|---|
| `particle_size_d10` | Tenth percentile of the particle size distribution. | quantity | µm | broad `pmd:PMD_0050051` |
| `particle_size_d90` | Ninetieth percentile of the particle size distribution. | quantity | µm | broad `pmd:PMD_0050051` |
| `particle_internal_porosity` | Porosity inside powder particles. | quantity | % | close `pmd:PMD_0020005` |
| `flowability` | Flowability of a powder (e.g. Hall flow time), with the method. | quantity | s/50 g | broad `pmd:PMD_0020335` |
| `apparent_density` | Apparent (bulk) density of a loose powder. | quantity | g/cm³ | broad `pmd:PMD_0000597` |
| `substrate_thickness` | Thickness of a substrate plate lot. | quantity | mm | broad `pmd:PMD_0050153` |
| `number_of_material_interfaces` | Number of material interfaces within the gauge section of a multi-material specimen. | quantity |  |  |

### MaterialOriginEnum

How the material of the workpiece was made; marks reference material tested alongside AM parts.

Used by: `material_origin`.

| Value | Description |
|---|---|
| `additive` |  |
| `wrought` |  |
| `cast` |  |
| `other` |  |

### MicrostructuralZoneEnum

Microstructural zone of a measurement point.

Used by: `microstructural_zone`.

| Value | Description |
|---|---|
| `layer_centre` |  |
| `heat_affected_band` |  |
| `interface` |  |
| `overlap_zone` |  |

### MotionSystemEnum

Kind of motion system and whether the head or the table moves.

| Value | Description |
|---|---|
| `articulated_robot` |  |
| `gantry` |  |
| `cnc_table` |  |
| `hybrid_machine` | Machine tool combining deposition and machining. |

### NozzleTypeEnum

Kind of powder nozzle.

| Value | Description |
|---|---|
| `lateral` |  |
| `continuous_coaxial` |  |
| `discrete_coaxial` |  |

### ParameterSourceEnum

Where the settings of this procedure came from.

Used by: `parameter_source`.

| Value | Description |
|---|---|
| `previous_study` |  |
| `screening` |  |
| `design_of_experiments` |  |
| `model` | Settings computed by a model. |
| `vendor` | Settings recommended by the machine or feedstock vendor. |
| `proprietary_data` |  |
| `trial_and_error` |  |

### ParticleMorphologyEnum

Particle shape class of a powder.

Used by: `particle_morphology`.

| Value | Description |
|---|---|
| `spherical` |  |
| `spherical_with_satellites` |  |
| `irregular` |  |
| `angular` |  |

### ParticleSizeMethodEnum

Method of the size data.

Used by: `particle_size_method`.

| Value | Description |
|---|---|
| `sieve_specification` | Size range as specified by sieving (nominal). |
| `sieve_analysis` |  |
| `laser_diffraction` |  |
| `image_analysis` |  |

### PowerSourceCharacteristicEnum

Static characteristic and control of the welding power source.

| Value | Description |
|---|---|
| `constant_voltage` |  |
| `constant_current` |  |
| `digitally_controlled` |  |

### ProductionRouteEnum

How the feedstock was produced.

Used by: `production_route`.

| Value | Description |
|---|---|
| `gas_atomisation` | Gas atomisation (argon or nitrogen). |
| `water_atomisation` |  |
| `plasma_rotating_electrode` |  |
| `drawing` |  |
| `rolling` |  |

### RecoaterKindEnum

Kind of recoater and powder supply.

| Value | Description |
|---|---|
| `hard_blade` |  |
| `soft_blade` |  |
| `brush` |  |
| `roller` |  |
| `rake` |  |

### SectionPlaneEnum

Plane of a section or specimen face in the workpiece frame.

Used by: `section_plane`.

| Value | Description |
|---|---|
| `xy` |  |
| `yz` |  |
| `xz` |  |
| `bd_td` | Plane spanned by build direction and travel direction. |
| `bd_sd` | Plane spanned by build direction and step-over direction. |
| `td_sd` | Plane spanned by travel direction and step-over direction. |
| `other` |  |

### SpecimenOrientationEnum

Specimen axis relative to the workpiece frame.

Used by: `specimen_orientation`.

| Value | Description |
|---|---|
| `along_build_direction` | Often called "vertical". |
| `along_travel_direction` | Often called "horizontal" or "longitudinal". |
| `transverse` | Perpendicular to both. |
| `other` | Use orientation_angle. |

### SpecimenSizeClassEnum

Size class of the specimen.

Used by: `specimen_size_class`.

| Value | Description |
|---|---|
| `standard` |  |
| `sub_size` |  |
| `miniature` |  |
| `micro` |  |

### StatisticEnum

Which statistic the value is.

Used by: `statistic`.

| Value | Description |
|---|---|
| `mean` |  |
| `rms` | Root mean square. |
| `median` |  |
| `minimum` |  |
| `maximum` |  |
| `single_value` | A single measured or stated value. |

### SurfaceConditionEnum

Surface condition at test.

Used by: `surface_condition`.

| Value | Description |
|---|---|
| `as_built` |  |
| `machined` |  |
| `ground` |  |
| `polished` |  |

### TemplateStatusEnum

Life-cycle status of a template.

Used by: `template_status`.

| Value | Description |
|---|---|
| `draft` |  |
| `active` |  |
| `retired` |  |

### TessellationEnum

How cells fill the part.

Used by: `cell_tessellation`.

| Value | Description |
|---|---|
| `periodic` |  |
| `conformal` | Conformal to the outer geometry. |
| `stochastic` | Stochastic, such as Voronoi. |

### UnitCellTypeEnum

Type of unit cell, with sheet or skeletal variant for TPMS.

Used by: `unit_cell_type`.

| Value | Description |
|---|---|
| `bcc` | Body-centred cubic strut cell. |
| `fcc` | Face-centred cubic strut cell. |
| `dodecahedron` |  |
| `diamond` |  |
| `gyroid` | Gyroid TPMS (state sheet or skeletal variant in the description). |
| `schwarz_primitive` | Schwarz primitive TPMS (state sheet or skeletal variant in the description). |
| `honeycomb_like` |  |
| `other` |  |

### ValueRoleEnum

Whether the value was specified, is nominal, was measured, or was derived.

Used by: `value_role`.

| Value | Description |
|---|---|
| `specified` | Setpoint or prescribed value. |
| `nominal` | Datasheet, certificate or design value. |
| `measured` | Measured value copied into the metadata (e.g. mean current from the machine log). |
| `derived` | Calculated from other values; state how in derivation. |

### ZoneClassEnum

Position relative to transient zones.

Used by: `zone_class`.

| Value | Description |
|---|---|
| `start_transient` |  |
| `steady_state` |  |
| `end_transient` |  |
| `first_layers` |  |

<!-- END GENERATED REFERENCE -->
