# Deposition module

The deposition module holds the plans and runs of additive deposition:

- **directed energy deposition (DED)** with an arc (wire arc additive manufacturing, WAAM), a laser or an electron beam, from wire or powder;
- **powder bed fusion (PBF)** with a laser or an electron beam;
- **material extrusion** of polymer or metal-filled filament.

It is the largest module, because these processes have the most settings. The settings come from the literature catalogue: path and strategy, atmosphere, thermal management, energy source, feedstock delivery, process control and multi-material design.

Schema file: `src/dp_mse/schema/dp_mse_deposition.yaml`.

## Procedures and setting bundles

The DED procedures share most of their settings, so each setting is defined once, in a **setting bundle** (mixin). The procedure classes combine the bundles ([pattern 9](../design-patterns.md#pattern-9-setting-bundles-and-overrides-inside-a-plan)):

| Procedure | Bundles (mixins) |
|---|---|
| `DEDProcedure` (any DED process) | path, atmosphere, thermal management, multi-material design |
| `WAAMProcedure` | the DED bundles + arc source + wire feed |
| `LaserDEDProcedure` | the DED bundles + laser source + powder feed + wire feed |
| `ElectronBeamDEDProcedure` | the DED bundles + electron beam + wire feed |
| `PBFProcedure` | powder bed + path + laser source + electron beam + atmosphere + multi-material design |
| `MaterialExtrusionProcedure` | path + powder bed (build platform) and its own nozzle settings |

What each bundle covers:

- **`DepositionPathSettingsMixin`**: travel speed, layer height, strategy, hatch, oscillation, slicing, torch angle, number of layers, toolpath program.
- **`AtmosphereSettingsMixin`**: shielding gas and its flow, purity, oxygen and moisture limits, build environment.
- **`ThermalManagementSettingsMixin`**: interpass temperature, dwell logic and time, preheat temperature, coolant temperature, substrate insulation.
- **`ArcSourceSettingsMixin`**: process variant and synergic program, current, voltage, pulse settings, polarity, contact tip to work distance, plasma gas.
- **`LaserSourceSettingsMixin`**: power, spot diameter and its definition, focus offset, beam profile, pulse settings.
- **`ElectronBeamSettingsMixin`**: accelerating voltage, beam current, spot diameter, deflection frequency, chamber pressure.
- **`WireFeedSettingsMixin`**: wire feed speed, angle, direction and tip position.
- **`PowderFeedSettingsMixin`**: powder feed rate and setpoint, carrier and secondary gas, working distance, powder focus and spot.
- **`MultiMaterialDesignMixin`**: how the composition changes in graded and multi-material builds: direction, profile, steps, gradation law, design files.
- **`PowderBedSettingsMixin`**: recoating, dosing, build platform temperature, scan field and rotation, contours, layer preheating, gas flow.

`DEDProcedure` adds the slots that are not settings of one topic:

- the process control loop: `control_mode`, controlled and manipulated variable, controller structure and parameters;
- the substrate preparation;
- the fixturing;
- a reference trajectory;
- the schedule of hybrid builds (`hybrid_build_schedule`).

## Overrides inside a plan

```mermaid
classDiagram
  direction LR
  class DEDProcedure
  class LayerBlock
  class MaterialFeed
  class HybridBuildSchedule
  class PBFProcedure
  class ExposureParameterSet
  class SupportSpecification

  DEDProcedure *-- "*" MaterialFeed : material_feeds
  DEDProcedure *-- "*" LayerBlock : layer_schedule
  DEDProcedure *-- "0..1" HybridBuildSchedule : hybrid_build_schedule
  LayerBlock *-- "*" MaterialFeed : material_feeds
  PBFProcedure *-- "*" ExposureParameterSet : exposure_parameter_sets
  PBFProcedure *-- "0..1" SupportSpecification : support_specification
```

- **`MaterialFeed`**: one feedstock stream: which lot (`fed_material`), through which feeder (`feeding_device`), at which rate and setpoint, with which designed share and role (`single`, `lead_wire`, `trail_wire`, `primary_powder`, `secondary_powder`). Tandem WAAM has two wire feeds; laser DED with two hoppers has two powder feeds.
- **`LayerBlock`**: a range of layers and the settings that differ there. It can state any DED setting and its own material feeds. A graded wall is a sequence of blocks with changing `designed_fraction`.
- **`ExposureParameterSet`**: beam settings for one region kind of a PBF part (contour, infill, down-skin, up-skin, support).
- **`SupportSpecification`**: support structures of a PBF part.
- **`HybridBuildSchedule`**: how deposition and machining alternate, i.e. machining interval, allowance, removed stock and the toolpath program.

[`LaserDEDProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/LaserDEDProcedure-001.yaml) (a wall graded from 316L to Inconel 625) and [`PBFProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/PBFProcedure-001.yaml) (region-specific exposure) show both mechanisms.

## The deposition run

`DEDDeposition` is the activity of one DED build. It is a `ManufacturingProcess`, so it has all process-step slots. Its `realized_plan` is a run node of a `DEDProcedure` subclass, with `record_type` naming which one. On top, it records facts that only exist for the run:

- `deposition_time` and `total_build_time`;
- `build_job_layout`: one part, or several parts in series or in parallel;
- `process_events`: pauses, aborts, parameter changes, with time and layer;
- `deposition_efficiency`: usually a derived value, with its derivation;
- `ambient_temperature` and `ambient_humidity`.

PBF and material-extrusion builds have no run class of their own yet. They are `ManufacturingProcess` activities whose plan is a `PBFProcedure` or `MaterialExtrusionProcedure`.

## Rare settings: the deposition attribute types

Settings that the literature reports only sometimes did not get a named slot. Record them as generic attributes, typed from [DepositionAttributeTypeEnum](#depositionattributetypeenum) ([pattern 5](../design-patterns.md#pattern-5-named-settings-and-generic-attributes)). Examples are arc details (upslope and downslope time), derived energy inputs, construction-scale spraying and extrusion, and consumption figures.

---

!!! abstract "Reference"
    Everything below is generated from the schema: the classes of this module, grouped by kind, then its vocabularies. To change it, edit the schema and run `just gen-module-docs`.

<!-- BEGIN GENERATED REFERENCE -->

<!-- Generated by scripts/gen_module_docs.py from the schema and tests/data/valid/. Edit the schema, not this block. -->

## Classes at a glance

| Class | Kind | Description |
|---|---|---|
| [DEDDeposition](#deddeposition) | activity | A deposition run of a directed energy deposition process (arc, laser or electron beam; wire or powder). |
| [DEDProcedure](#dedprocedure) | plan | Plan of a directed energy deposition run or template. |
| [WAAMProcedure](#waamprocedure) | plan | Plan of a wire arc additive manufacturing (arc DED) run or template: a DEDProcedure with the arc-source and wire-feed settings (GMAW including CMT, coldArc, STT and pulsed variants, GTAW, plasma). |
| [LaserDEDProcedure](#laserdedprocedure) | plan | Plan of a laser DED run or template, with powder and/or wire. |
| [ElectronBeamDEDProcedure](#electronbeamdedprocedure) | plan | Plan of an electron-beam wire DED run or template. |
| [MaterialExtrusionProcedure](#materialextrusionprocedure) | plan | Plan of a material-extrusion build (FFF / FDM with polymer or metal-filled filament). |
| [PBFProcedure](#pbfprocedure) | plan | Plan of a powder bed fusion build or template (laser or electron beam). |
| [LayerBlock](#layerblock) | part of a record | A range of layers with the settings that differ from its procedure. |
| [MaterialFeed](#materialfeed) | part of a record | One feedstock stream — which material lot, through which feeder, at which rate, with which designed share. |
| [HybridBuildSchedule](#hybridbuildschedule) | part of a record | Inlined record of how deposition and machining steps alternate in one build. |
| [ExposureParameterSet](#exposureparameterset) | part of a record | The beam settings for one region kind of the part. |
| [SupportSpecification](#supportspecification) | part of a record | Support structures between platform and part or under overhangs. |
| [DepositionPathSettingsMixin](#depositionpathsettingsmixin) | mixin | Motion, path and build-strategy settings of a deposition plan. |
| [MultiMaterialDesignMixin](#multimaterialdesignmixin) | mixin | Design of functionally graded and multi-material builds. |
| [ArcSourceSettingsMixin](#arcsourcesettingsmixin) | mixin | Arc settings. |
| [LaserSourceSettingsMixin](#lasersourcesettingsmixin) | mixin | Laser settings. |
| [ElectronBeamSettingsMixin](#electronbeamsettingsmixin) | mixin | Electron-beam settings. |
| [PowderBedSettingsMixin](#powderbedsettingsmixin) | mixin | Settings that exist only in powder bed processes — recoating, platform temperature, scan-field geometry, layer preheating, gas flow. |
| [AtmosphereSettingsMixin](#atmospheresettingsmixin) | mixin | Shielding gas, gas flows, purity and atmosphere limits of a deposition plan. |
| [ThermalManagementSettingsMixin](#thermalmanagementsettingsmixin) | mixin | Interpass control, dwell, preheat and cooling settings of a deposition plan. |
| [WireFeedSettingsMixin](#wirefeedsettingsmixin) | mixin | Wire-feed settings for arc, laser-wire and electron-beam wire processes. |
| [PowderFeedSettingsMixin](#powderfeedsettingsmixin) | mixin | Powder-feed and nozzle-gas settings for laser powder DED. |

**How to read the tables:**
- *Card.* `0..1` = optional, one value; `0..*` = optional, a list; `1` = required; *rec.* = recommended.
- *Range* (ref.) = give the IRI of a record kept elsewhere (usually the registry); (inlined) = write the record in place. *values:* names the vocabulary of a term slot.
- *Unit* is the typical unit (UCUM code) as a hint for forms; every value states its own unit (QUDT) in the record.
- *(narrowed)* marks an inherited slot whose range or cardinality the class restricts.

## Activities and datasets

What happened (activities) and what was published (datasets).

### DEDDeposition

is_a [ManufacturingProcess](core.md#manufacturingprocess) · class_uri `prov:Activity` · [schema reference](../elements/DEDDeposition.md)

A deposition run of a directed energy deposition process (arc, laser or electron beam; wire or powder). Its realized_plan is an inlined DEDProcedure, or one of its subclasses, that is based_on a template. Formerly WAAMDeposition.

<small>Mappings: close `pmd:PMD_0000900`</small>

Has every slot of [ManufacturingProcess](core.md#manufacturingprocess).

```mermaid
classDiagram
  direction LR
  ManufacturingProcess <|-- DEDDeposition
  DEDDeposition *-- "*" ProcessEvent : process_events
  DEDDeposition *-- "0..1" DEDProcedure : realized_plan
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `build_job_layout` | [BuildJobLayoutEnum](#buildjoblayoutenum) | 0..1 |  | How several parts share the build (single part, in series, in parallel with interleaved layers). |
| `deposition_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `s` | Time the heat source was on (arc-on or beam-on time).<br><small>Mappings: close `pmd:PMD_0000143`</small> |
| `total_build_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `min` | Time from the first ignition to the end of the last layer, including dwell times.<br><small>Mappings: close `pmd:PMD_0000143`</small> |
| `process_events` | [ProcessEvent](core.md#processevent) (inlined) | 0..* |  | Events, interventions and aborts during the run, with time, layer or position.<br><small>Mappings: broad `obo:BFO_0000117`</small> |
| `deposition_efficiency` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Share of the delivered feedstock mass that ends up in the deposit (value role derived).<br><small>Mappings: broad `pmd:PMD_0000008`</small> |
| `ambient_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Air temperature at the machine during the run.<br><small>Mappings: broad `pmd:PMD_0000967`</small> |
| `ambient_humidity` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Relative humidity at the machine or test rig during the run.<br><small>Mappings: broad `pmd:PMD_0080079`</small> |
| `realized_plan` *(narrowed)* | [DEDProcedure](#dedprocedure) (inlined) | 0..1 |  | The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity. |

<details markdown="1">
<summary>Example: <code>DEDDeposition-001.yaml</code></summary>

[`tests/data/valid/DEDDeposition-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-001.yaml)

```yaml
# A WAAM build: machine, tools, material, plan (deltas only), configuration, output.
id: ex:run/waam-2026-001
title: ["Deposition of wall 2026-001"]
type: {id: ex:vocab/gmaw-waam, title: "GMAW-based wire arc additive manufacturing"}
started_at_time: "2026-11-03T09:12:00+01:00"
ended_at_time: "2026-11-03T11:14:00+01:00"
used_machine: [ex:machine/waam-cell-01]
used_tool: [ex:tool/torch-01, ex:tool/contact-tip-12]
used_material: [ex:material/wire-er70s6-lot-4711, ex:material/plate-s235jr-0815]
realized_plan:
  id: ex:run/waam-2026-001/procedure
  title: "Procedure as run for waam-2026-001"
  based_on: ex:sop/waam-er70s6-pulse-v2
  number_of_layers: 42
uses_configuration:
  - id: ex:run/waam-2026-001/power-source-config
    title: "Power source set-up for run waam-2026-001"
    based_on: ex:config/titan-xq-400-std
    configures: ex:machine/ewm-titan-xq-400
generated_item: [ex:workpiece/wall-2026-001]
precedes: [ex:run/cutting-2026-001]
```

</details>

<details markdown="1">
<summary>Example: <code>DEDDeposition-002.yaml</code></summary>

[`tests/data/valid/DEDDeposition-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-002.yaml)

```yaml
# One run of the parameter study in ExperimentalDesign-001. The plan is the run node of a laser
# DED template (record_type names the subclass); it states only the factor settings of this
# design point. The run records a pause and a derived deposition efficiency with its inputs.
id: ex:run/ldded-2026-031
title: ["316L wall 2026-031, design point P2-V1"]
type: {id: ex:vocab/laser-powder-ded, title: "laser powder DED"}
started_at_time: "2026-11-18T08:40:00+01:00"
ended_at_time: "2026-11-18T09:55:00+01:00"
used_machine: [ex:machine/ldded-cell-02]
used_material: [ex:material/powder-316l-lot-2026-17, ex:material/plate-316l-2026-05]
part_of_design: ex:doe/ldded-316l-power-speed
design_point: "P2-V1"
realized_plan:
  record_type: LaserDEDProcedure
  id: ex:run/ldded-2026-031/procedure
  title: "Procedure as run for ldded-2026-031"
  based_on: ex:sop/ldded-316l-wall-v1
  laser_power:
    - {value: 1800, unit: unit:W, has_quantity_type: quantitykind:Power}
  travel_speed:
    - {value: 8, unit: unit:MilliM-PER-SEC, has_quantity_type: quantitykind:Speed}
build_job_layout: single_part
process_events:
  - event_type: pause
    at_layer: 23
    event_time: "2026-11-18T09:10:00+01:00"
    affected_setting: "powder hopper refilled; deposition resumed after 4 min"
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
generated_item: [ex:workpiece/wall-2026-031]
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

## Plans: procedures and configurations

Templates (standard procedures, standard configurations) and the run nodes based on them.

### DEDProcedure

is_a [Procedure](core.md#procedure) · mixins [DepositionPathSettingsMixin](#depositionpathsettingsmixin), [AtmosphereSettingsMixin](#atmospheresettingsmixin), [ThermalManagementSettingsMixin](#thermalmanagementsettingsmixin), [MultiMaterialDesignMixin](#multimaterialdesignmixin) · class_uri `prov:Plan` · [schema reference](../elements/DEDProcedure.md)

Plan of a directed energy deposition run or template. WAAMProcedure, LaserDEDProcedure and ElectronBeamDEDProcedure specialise it.

<small>Mappings: broad `obo:IAO_0000104`</small>

Held by: `realized_plan` of [DEDDeposition](#deddeposition).

Has every slot of [Procedure](core.md#procedure), and the slots of its mixins.

Specialised by: [WAAMProcedure](#waamprocedure), [LaserDEDProcedure](#laserdedprocedure), [ElectronBeamDEDProcedure](#electronbeamdedprocedure).

```mermaid
classDiagram
  direction LR
  Procedure <|-- DEDProcedure
  DepositionPathSettingsMixin <|.. DEDProcedure
  class DepositionPathSettingsMixin {
    <<mixin>>
  }
  AtmosphereSettingsMixin <|.. DEDProcedure
  class AtmosphereSettingsMixin {
    <<mixin>>
  }
  ThermalManagementSettingsMixin <|.. DEDProcedure
  class ThermalManagementSettingsMixin {
    <<mixin>>
  }
  MultiMaterialDesignMixin <|.. DEDProcedure
  class MultiMaterialDesignMixin {
    <<mixin>>
  }
  DEDProcedure *-- "*" MaterialFeed : material_feeds
  DEDProcedure *-- "*" LayerBlock : layer_schedule
  DEDProcedure *-- "0..1" HybridBuildSchedule : hybrid_build_schedule
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `deposition_process_type` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..1 |  | Vendor-neutral process type — energy source (arc, laser, electron beam, plasma) × feedstock form (wire, powder) × atmosphere — with trade names as alternative labels.<br><small>Mappings: broad `pmd:PMD_0000900`</small> |
| `material_feeds` | [MaterialFeed](#materialfeed) (inlined) | 0..* |  | The feedstock streams of the deposition — one entry per wire or powder feeder.<br><small>Mappings: close `obo:OBI_0000293`</small> |
| `layer_schedule` | [LayerBlock](#layerblock) (inlined) | 0..* |  | Layer ranges whose settings differ from the procedure-level settings.<br><small>Mappings: related `obo:BFO_0000117`</small> |
| `control_mode` | [ControlModeEnum](#controlmodeenum) | 0..1 |  | Whether the deposition runs open loop or closed loop. |
| `controlled_variable` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..1 |  | The process output a closed-loop controller keeps at its reference (e.g. layer height, melt-pool width, cooling rate).<br><small>Mappings: broad `pmd:PMD_0000008`</small> |
| `manipulated_variable` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..1 |  | The setting a closed-loop controller adjusts (e.g. travel speed, laser power, wire feed speed).<br><small>Mappings: broad `pmd:PMD_0000008`</small> |
| `controller_parameters` | [Document](../elements/Document.md) (inlined) | 0..1 |  | Controller and process-model parameters with model identity and version (gains, model coefficients, horizons).<br><small>Mappings: related `obo:IAO_0000010`</small> |
| `controller_structure` | [DefinedTerm](../elements/DefinedTerm.md) (inlined)<br>values: [ControllerStructureEnum](#controllerstructureenum) | 0..1 |  | Structure of the controller, from the list of controller structures (PID, state feedback, model-predictive, backstepping). |
| `control_sampling_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `s` | Sampling time of the digital controller, and whether it was designed in continuous or discrete time.<br><small>Mappings: broad `pmd:PMD_0000143`</small> |
| `substrate_preparation` | `string` | 0..* |  | Preparation of the substrate before deposition, in order (milling, grinding, sandblasting, brushing, solvent cleaning, drying).<br><small>Mappings: broad `pmd:PMD_0000560`</small> |
| `fixturing` | `string` | 0..1 |  | How the substrate is clamped or fixed (clamps and their positions, jig, isolation, cooled fixture). |
| `reference_trajectory` | [Document](../elements/Document.md) (inlined) | 0..1 |  | The reference profile a controlled output must follow (e.g. bead width or layer height along the path).<br><small>Mappings: close `obo:IAO_0000005`</small> |
| `hybrid_build_schedule` | [HybridBuildSchedule](#hybridbuildschedule) (inlined) | 0..1 |  | How deposition and machining steps alternate in one build (hybrid additive-subtractive manufacturing). |
| `based_on` *(narrowed)* | [DEDProcedure](#dedprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [DEDProcedure](#dedprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

Used in [`DEDDeposition-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-001.yaml), [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

### WAAMProcedure

is_a [DEDProcedure](#dedprocedure) · mixins [ArcSourceSettingsMixin](#arcsourcesettingsmixin), [WireFeedSettingsMixin](#wirefeedsettingsmixin) · class_uri `prov:Plan` · [schema reference](../elements/WAAMProcedure.md)

Plan of a wire arc additive manufacturing (arc DED) run or template: a DEDProcedure with the arc-source and wire-feed settings (GMAW including CMT, coldArc, STT and pulsed variants, GTAW, plasma). As a template it holds the full parameter set; as a run node it holds only the settings that differ from its template.

<small>Mappings: related `pmd:PMD_0000901`</small>

> Settings without a named slot go into has_quantitative_attribute / has_qualitative_attribute.

Has every slot of [DEDProcedure](#dedprocedure), and the slots of its mixins.

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `based_on` *(narrowed)* | [WAAMProcedure](#waamprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [WAAMProcedure](#waamprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

<details markdown="1">
<summary>Example: <code>WAAMProcedure-001.yaml</code></summary>

[`tests/data/valid/WAAMProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/WAAMProcedure-001.yaml)

```yaml
# A run node: based on an SOP, it states only the settings that differ.
id: ex:run/waam-2026-001/procedure
title: "Procedure as run for waam-2026-001"
based_on: ex:sop/waam-er70s6-pulse-v2
interpass_temperature:
  - {value: 300, upper_bound: 300, unit: unit:DEG_C, has_quantity_type: quantitykind:Temperature}
number_of_layers: 42
toolpath_program: {id: ex:files/wall_220x20x70_osc.mpf, title: "CNC program"}
```

</details>

<details markdown="1">
<summary>Example: <code>WAAMProcedure-002.yaml</code></summary>

[`tests/data/valid/WAAMProcedure-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/WAAMProcedure-002.yaml)

```yaml
# The WAAM settings as used in a full SOP template (all 13 named slots that apply).
id: ex:sop/waam-er70s6-pulse-v2
title: "SOP WAAM thin wall, ER70S-6, synergic pulse"
template_version: "2"
previous_version: ex:sop/waam-er70s6-pulse-v1
template_status: active
arc_process_variant:
  - value: "synergic pulsed GMAW (EWM MAG-PULS)"
wire_feed_speed:
  - {value: 8, unit: unit:M-PER-MIN, has_quantity_type: quantitykind:Speed}
travel_speed:
  - {value: 0.4, unit: unit:M-PER-MIN, has_quantity_type: quantitykind:Speed}
contact_tip_to_work_distance:
  - {value: 15, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
shielding_gas:
  - value: "Ar + 20 % CO2"
shielding_gas_flow_rate:
  - {value: 17, unit: unit:L-PER-MIN, has_quantity_type: quantitykind:VolumeFlowRate}
interlayer_dwell_logic: temperature_triggered
interpass_temperature:
  - {value: 400, upper_bound: 400, unit: unit:DEG_C, has_quantity_type: quantitykind:Temperature}
deposition_strategy: oscillation
programmed_layer_height:
  - {value: 1.7, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
number_of_layers: 40
```

</details>

Also used in [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml), [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

### LaserDEDProcedure

is_a [DEDProcedure](#dedprocedure) · mixins [LaserSourceSettingsMixin](#lasersourcesettingsmixin), [PowderFeedSettingsMixin](#powderfeedsettingsmixin), [WireFeedSettingsMixin](#wirefeedsettingsmixin) · class_uri `prov:Plan` · [schema reference](../elements/LaserDEDProcedure.md)

Plan of a laser DED run or template, with powder and/or wire.

<small>Mappings: related `pmd:PMD_0000900`</small>

Has every slot of [DEDProcedure](#dedprocedure), and the slots of its mixins.

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `based_on` *(narrowed)* | [LaserDEDProcedure](#laserdedprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [LaserDEDProcedure](#laserdedprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

<details markdown="1">
<summary>Example: <code>LaserDEDProcedure-001.yaml</code></summary>

[`tests/data/valid/LaserDEDProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/LaserDEDProcedure-001.yaml)

```yaml
# A laser powder DED template for a graded wall from 316L to Inconel 625. Two material feeds
# (one hopper each) and a layer schedule: every LayerBlock states only what differs from the
# procedure, here the designed share of each feed and one power change.
id: ex:sop/ldded-316l-in625-graded-v1
title: "Laser DED graded wall, 316L to IN625"
template_version: "1"
template_status: draft
laser_power:
  - {value: 1800, unit: unit:W, has_quantity_type: quantitykind:Power}
laser_spot_diameter:
  - {value: 2.0, unit: unit:MilliM, has_quantity_type: quantitykind:Diameter}
spot_definition: [one_over_e_squared, on_surface]
beam_intensity_profile: top_hat
travel_speed:
  - {value: 10, unit: unit:MilliM-PER-SEC, has_quantity_type: quantitykind:Speed}
programmed_layer_height:
  - {value: 0.5, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
number_of_layers: 60
deposition_strategy: bidirectional
carrier_gas:
  - value: "Ar 4.6"
carrier_gas_flow_rate:
  - {value: 5, unit: unit:L-PER-MIN, has_quantity_type: quantitykind:VolumeFlowRate}
shielding_gas:
  - value: "Ar 4.6"
shielding_gas_flow_rate:
  - {value: 15, unit: unit:L-PER-MIN, has_quantity_type: quantitykind:VolumeFlowRate}
build_environment: local_shielding_only
interlayer_dwell_logic: fixed_time
interlayer_dwell_time:
  - {value: 30, unit: unit:SEC, has_quantity_type: quantitykind:Time}
gradient_direction: along_build_direction
gradient_profile: steps
gradient_representation: layer_block_table
material_feeds:
  - fed_material: ex:material/powder-316l-lot-2026-17
    feeding_device: ex:machine/powder-feeder-01
    feed_role: primary_powder
  - fed_material: ex:material/powder-in625-lot-2026-03
    feeding_device: ex:machine/powder-feeder-01
    feed_role: secondary_powder
layer_schedule:
  - first_layer: 1
    last_layer: 20
    material_feeds:
      - fed_material: ex:material/powder-316l-lot-2026-17
        designed_fraction:
          - {value: 100, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
        feed_rate:
          - {value: 8, unit: unit:GM-PER-MIN, has_quantity_type: quantitykind:MassFlowRate}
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
  - first_layer: 41
    last_layer: 60
    material_feeds:
      - fed_material: ex:material/powder-in625-lot-2026-03
        designed_fraction:
          - {value: 100, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
```

</details>

Also used in [`DEDDeposition-002.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-002.yaml).

### ElectronBeamDEDProcedure

is_a [DEDProcedure](#dedprocedure) · mixins [ElectronBeamSettingsMixin](#electronbeamsettingsmixin), [WireFeedSettingsMixin](#wirefeedsettingsmixin) · class_uri `prov:Plan` · [schema reference](../elements/ElectronBeamDEDProcedure.md)

Plan of an electron-beam wire DED run or template.

<small>Mappings: related `pmd:PMD_0000900`</small>

Has every slot of [DEDProcedure](#dedprocedure), and the slots of its mixins.

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `based_on` *(narrowed)* | [ElectronBeamDEDProcedure](#electronbeamdedprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [ElectronBeamDEDProcedure](#electronbeamdedprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### MaterialExtrusionProcedure

is_a [Procedure](core.md#procedure) · mixins [DepositionPathSettingsMixin](#depositionpathsettingsmixin), [PowderBedSettingsMixin](#powderbedsettingsmixin) · class_uri `prov:Plan` · [schema reference](../elements/MaterialExtrusionProcedure.md)

Plan of a material-extrusion build (FFF / FDM with polymer or metal-filled filament). From PowderBedSettingsMixin only build_platform_temperature applies (heated bed).

<small>Mappings: related `pmd:PMD_0200004`</small>

Has every slot of [Procedure](core.md#procedure), and the slots of its mixins.

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `nozzle_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Set temperature of the extruder nozzle.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `nozzle_diameter` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Diameter of the extrusion nozzle.<br><small>Mappings: broad `pmd:PMD_0050051`</small> |
| `extrusion_multiplier` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Flow factor applied by the slicer to the computed extrusion volume (1.0 = nominal). |
| `part_cooling_fan` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Setting of the part-cooling fan (off, or share of full speed), per layer block when it varies. |
| `slicer_software` | `string` | 0..1 |  | Slicer that produced the machine program, with version and profile.<br><small>Mappings: close `obo:IAO_0000010`</small> |
| `based_on` *(narrowed)* | [MaterialExtrusionProcedure](#materialextrusionprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [MaterialExtrusionProcedure](#materialextrusionprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### PBFProcedure

is_a [Procedure](core.md#procedure) · mixins [PowderBedSettingsMixin](#powderbedsettingsmixin), [DepositionPathSettingsMixin](#depositionpathsettingsmixin), [LaserSourceSettingsMixin](#lasersourcesettingsmixin), [ElectronBeamSettingsMixin](#electronbeamsettingsmixin), [AtmosphereSettingsMixin](#atmospheresettingsmixin), [MultiMaterialDesignMixin](#multimaterialdesignmixin) · class_uri `prov:Plan` · [schema reference](../elements/PBFProcedure.md)

Plan of a powder bed fusion build or template (laser or electron beam). Settings shared with DED keep their slots.

<small>Mappings: broad `obo:IAO_0000104`</small>

Has every slot of [Procedure](core.md#procedure), and the slots of its mixins.

```mermaid
classDiagram
  direction LR
  Procedure <|-- PBFProcedure
  PowderBedSettingsMixin <|.. PBFProcedure
  class PowderBedSettingsMixin {
    <<mixin>>
  }
  DepositionPathSettingsMixin <|.. PBFProcedure
  class DepositionPathSettingsMixin {
    <<mixin>>
  }
  LaserSourceSettingsMixin <|.. PBFProcedure
  class LaserSourceSettingsMixin {
    <<mixin>>
  }
  ElectronBeamSettingsMixin <|.. PBFProcedure
  class ElectronBeamSettingsMixin {
    <<mixin>>
  }
  AtmosphereSettingsMixin <|.. PBFProcedure
  class AtmosphereSettingsMixin {
    <<mixin>>
  }
  MultiMaterialDesignMixin <|.. PBFProcedure
  class MultiMaterialDesignMixin {
    <<mixin>>
  }
  PBFProcedure *-- "*" ExposureParameterSet : exposure_parameter_sets
  PBFProcedure *-- "0..1" SupportSpecification : support_specification
  PBFProcedure *-- "0..1" CellularArchitecture : cellular_architecture
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `pbf_process_type` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..1 |  | Vendor-neutral process type (laser or electron-beam powder bed fusion, metal or polymer), with trade names (SLM, LLM, DMLS, SEBM, SLS) as alternative labels.<br><small>Mappings: broad `pmd:PMD_0000900`</small> |
| `exposure_parameter_sets` | [ExposureParameterSet](#exposureparameterset) (inlined) | 0..* |  | The beam settings per region kind of the part (contour, infill, support, up-skin, down-skin, preheat).<br><small>Mappings: broad `obo:BFO_0000051`</small> |
| `support_specification` | [SupportSpecification](#supportspecification) (inlined) | 0..1 |  | The support structures of the build job or part. |
| `cellular_architecture` | [CellularArchitecture](core.md#cellulararchitecture) (inlined) | 0..1 |  | The designed cellular architecture of a lattice workpiece (on a Workpiece) or of the build design (on a PBFProcedure). |
| `based_on` *(narrowed)* | [PBFProcedure](#pbfprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [PBFProcedure](#pbfprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

<details markdown="1">
<summary>Example: <code>PBFProcedure-001.yaml</code></summary>

[`tests/data/valid/PBFProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/PBFProcedure-001.yaml)

```yaml
# A laser powder bed fusion parameter set. Beam settings differ per region of the part, so
# each region kind gets an ExposureParameterSet that states only its own values.
id: ex:sop/lpbf-316l-30um-v3
title: "L-PBF 316L, 30 µm layers"
template_version: "3"
previous_version: ex:sop/lpbf-316l-30um-v2
template_status: active
pbf_process_type: {id: ex:vocab/laser-pbf, title: "laser powder bed fusion"}
programmed_layer_height:
  - {value: 0.03, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
layer_rotation_angle:
  - {value: 67, unit: unit:DEG, has_quantity_type: quantitykind:Angle}
deposition_strategy: contour_plus_infill
build_platform_temperature:
  - {value: 80, unit: unit:DEG_C, has_quantity_type: quantitykind:Temperature}
recoating_passes: 1
contour_count: 2
shielding_gas:
  - value: "Ar 4.6"
oxygen_limit:
  - {value: 1000, unit: unit:PPM, has_quantity_type: quantitykind:MoleFraction}
exposure_parameter_sets:
  - region_kind: infill
    laser_power:
      - {value: 200, unit: unit:W, has_quantity_type: quantitykind:Power}
    travel_speed:
      - {value: 800, unit: unit:MilliM-PER-SEC, has_quantity_type: quantitykind:Speed}
    hatch_distance:
      - {value: 0.10, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
  - region_kind: contour
    laser_power:
      - {value: 120, unit: unit:W, has_quantity_type: quantitykind:Power}
    travel_speed:
      - {value: 500, unit: unit:MilliM-PER-SEC, has_quantity_type: quantitykind:Speed}
  - region_kind: down_skin
    laser_power:
      - {value: 100, unit: unit:W, has_quantity_type: quantitykind:Power}
support_specification:
  support_type: block
  support_height:
    - {value: 3, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
  support_removal_method: "wire EDM, then grinding"
```

</details>

## Parts of records

Records without an IRI of their own. They are written in place, inside the record that holds them.

### LayerBlock

mixins [DepositionPathSettingsMixin](#depositionpathsettingsmixin), [AtmosphereSettingsMixin](#atmospheresettingsmixin), [ThermalManagementSettingsMixin](#thermalmanagementsettingsmixin), [ArcSourceSettingsMixin](#arcsourcesettingsmixin), [LaserSourceSettingsMixin](#lasersourcesettingsmixin), [ElectronBeamSettingsMixin](#electronbeamsettingsmixin), [WireFeedSettingsMixin](#wirefeedsettingsmixin), [PowderFeedSettingsMixin](#powderfeedsettingsmixin) · class_uri `dp_mse:LayerBlock` · [schema reference](../elements/LayerBlock.md)

A range of layers with the settings that differ from its procedure. It may carry any slot of the DED setting mixins; only overrides are stated.

<small>Mappings: related `obo:BFO_0000024`</small>

Held by: `layer_schedule` of [DEDProcedure](#dedprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `first_layer` | `integer` | 0..1 |  | Number of the first layer of the block (counting from 1 at the substrate).<br><small>Mappings: broad `obo:BFO_0000024`</small> |
| `last_layer` | `integer` | 0..1 |  | Number of the last layer of the block.<br><small>Mappings: broad `obo:BFO_0000024`</small> |
| `material_feeds` | [MaterialFeed](#materialfeed) (inlined) | 0..* |  | The feedstock streams of the deposition — one entry per wire or powder feeder.<br><small>Mappings: close `obo:OBI_0000293`</small> |

Used in [`LaserDEDProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/LaserDEDProcedure-001.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

### MaterialFeed

class_uri `dp_mse:MaterialFeed` · [schema reference](../elements/MaterialFeed.md)

One feedstock stream — which material lot, through which feeder, at which rate, with which designed share. Solves multi-wire and multi-hopper set-ups.

<small>Mappings: related `obo:OBI_0000293`</small>

Held by: `material_feeds` of [DEDProcedure](#dedprocedure), `material_feeds` of [LayerBlock](#layerblock).

```mermaid
classDiagram
  direction LR
  MaterialFeed --> "0..1" Material : fed_material
  MaterialFeed --> "0..1" Device : feeding_device
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `fed_material` | [Material](core.md#material) (ref.) | 0..1 |  | The material lot delivered by this stream.<br><small>Mappings: close `obo:OBI_0000293`</small> |
| `feeding_device` | [Device](../elements/Device.md) (ref.) | 0..1 |  | The wire feeder, powder feeder or hopper that delivers this stream.<br><small>Mappings: broad `obo:RO_0000057`</small> |
| `feed_rate` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Physical feed rate of the stream — mass flow for powder, speed (or mass rate) for wire; the quantity kind states which.<br><small>Mappings: broad `pmd:PMD_0080014`</small> |
| `feeder_setpoint` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Setpoint as entered at the feeder, in device units (rpm, r/min, rad/min, V, %).<br><small>Mappings: close `hto:HTO_0000032`</small> |
| `designed_fraction` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Intended share of this stream in the deposited material.<br><small>Mappings: broad `pmd:PMD_0020102`</small> |
| `feed_role` | [FeedRoleEnum](#feedroleenum) | 0..1 |  | Role of the stream (single, lead wire, trail wire, primary powder, secondary powder). |

Used in [`LaserDEDProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/LaserDEDProcedure-001.yaml), [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

### HybridBuildSchedule

class_uri `dp_mse:HybridBuildSchedule` · [schema reference](../elements/HybridBuildSchedule.md)

Inlined record of how deposition and machining steps alternate in one build. The machining paths reuse toolpath_program; the order of the steps is the precedes relation of the process steps.

<small>Mappings: related `pmd:PMD_0020143`</small>

Held by: `hybrid_build_schedule` of [DEDProcedure](#dedprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `machining_interval_layers` | `integer` | 0..1 |  | Number of deposited layers between two machining steps (1 = after every layer; 0 = only after the build). |
| `slice_thickness_after_machining` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Layer or slice thickness to which each deposit is machined.<br><small>Mappings: broad `pmd:PMD_0050153`</small> |
| `machining_allowance` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Stock left on the deposit for machining, as planned (value role nominal).<br><small>Mappings: broad `pmd:PMD_0050153`</small> |
| `removed_stock` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Stock actually removed in a machining step, from heights measured before and after (value role measured).<br><small>Mappings: broad `pmd:PMD_0050153`</small> |
| `head_spindle_offset` | `string` | 0..1 |  | Offsets in X, Y and Z between the deposition head (torch, nozzle) and the spindle in machine coordinates, with the nozzle gap.<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `toolpath_program` | [Document](../elements/Document.md) (inlined) | 0..1 |  | The machine or robot program that holds positions, speeds and per-segment changes, with generating software and version.<br><small>Mappings: close `obo:IAO_0000010`</small> |

### ExposureParameterSet

mixins [LaserSourceSettingsMixin](#lasersourcesettingsmixin), [ElectronBeamSettingsMixin](#electronbeamsettingsmixin), [DepositionPathSettingsMixin](#depositionpathsettingsmixin) · class_uri `dp_mse:ExposureParameterSet` · [schema reference](../elements/ExposureParameterSet.md)

The beam settings for one region kind of the part. Besides region_kind it carries only overrides of the beam and path slots (laser_power, travel_speed, hatch_distance, laser_spot_diameter, beam_current, focus_offset).

<small>Mappings: related `obo:IAO_0000007`</small>

Held by: `exposure_parameter_sets` of [PBFProcedure](#pbfprocedure), `layer_preheat_stages` of [PowderBedSettingsMixin](#powderbedsettingsmixin).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `region_kind` | [RegionKindEnum](#regionkindenum) | 0..1 |  | Region of the part the set applies to (contour, infill or bulk, support, up-skin, down-skin, preheat, MultiBeam contour). |

Used in [`PBFProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/PBFProcedure-001.yaml).

### SupportSpecification

class_uri `dp_mse:SupportSpecification` · [schema reference](../elements/SupportSpecification.md)

Support structures between platform and part or under overhangs.

Held by: `support_specification` of [PBFProcedure](#pbfprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `support_type` | [SupportTypeEnum](#supporttypeenum) | 0..1 |  | Kind of support (cone, block, lattice, tree, line). |
| `support_height` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Height of the supports between platform (or part) and the supported surface.<br><small>Mappings: broad `pmd:PMD_0080066`</small> |
| `support_spacing` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Distance between neighbouring supports.<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `support_contact_diameter` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Diameter of a support at its contact with the part.<br><small>Mappings: broad `pmd:PMD_0050051`</small> |
| `support_removal_method` | `string` | 0..1 |  | How parts were separated from supports and platform (mechanically, wire EDM, saw).<br><small>Mappings: broad `pmd:PMD_0000614`</small> |

Used in [`PBFProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/PBFProcedure-001.yaml).

## Setting bundles (mixins)

Slots shared by several classes. A mixin is never written on its own: its slots appear on the classes that use it.

### DepositionPathSettingsMixin

[schema reference](../elements/DepositionPathSettingsMixin.md)

Motion, path and build-strategy settings of a deposition plan.

Used by: [DEDProcedure](#dedprocedure), [LayerBlock](#layerblock), [MaterialExtrusionProcedure](#materialextrusionprocedure), [PBFProcedure](#pbfprocedure), [ExposureParameterSet](#exposureparameterset).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `travel_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm/s` | Travel (scanning) speed setpoint of the heat source relative to the substrate.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `toolpath_program` | [Document](../elements/Document.md) (inlined) | 0..1 |  | The machine or robot program that holds positions, speeds and per-segment changes, with generating software and version.<br><small>Mappings: close `obo:IAO_0000010`</small> |
| `deposition_strategy` | [DepositionStrategyEnum](#depositionstrategyenum) | 0..1 |  | Deposition pattern or scan strategy (unidirectional, bidirectional, zigzag, contour plus infill, cross-hatch, spiral, oscillation).<br><small>Mappings: broad `obo:IAO_0000007`</small> |
| `layer_rotation_angle` | [Quantity](core.md#quantity) (inlined) | 0..* | `deg` | Angle by which the track direction is rotated from one layer to the next (e.g. 90°).<br><small>Mappings: broad `pmd:PMD_0001035`</small> |
| `start_point_rule` | `string` | 0..1 |  | How the start point of a layer or contour is chosen (fixed, alternating, random). |
| `oscillation_amplitude` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Amplitude (or width) of a weaving motion across the travel direction.<br><small>Mappings: broad `pmd:PMD_0040001`</small> |
| `oscillation_frequency` | [Quantity](core.md#quantity) (inlined) | 0..* | `Hz` | Frequency of a weaving motion.<br><small>Mappings: close `pmd:PMD_0025007`</small> |
| `hatch_distance` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Distance between the centre lines of adjacent tracks within a layer (step-over).<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `track_overlap` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Overlap of adjacent tracks as share of the track width; convertible to hatch_distance only with the track width. |
| `programmed_layer_height` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Programmed z-increment per layer, and how it is adapted (fixed, calibrated, controlled).<br><small>Mappings: broad `pmd:PMD_0080066`</small> |
| `slicing_method` | [DefinedTerm](../elements/DefinedTerm.md) (inlined)<br>values: [SlicingMethodEnum](#slicingmethodenum) | 0..1 |  | How the part was divided into layers, from the list of slicing methods (planar, adaptive, multi-direction, curved layers); with curved layers the layer height is measured along the normal of the layer surface. |
| `number_of_layers` | `integer` | 0..1 |  | Planned number of layers. |
| `torch_angle` | [Quantity](core.md#quantity) (inlined) | 0..* | `deg` | Work and travel angle of the torch or processing head relative to the surface normal.<br><small>Mappings: broad `pmd:PMD_0001035`</small> |
| `deposition_orientation` | [DepositionOrientationEnum](#depositionorientationenum) | 0..1 |  | Orientation of the deposition relative to gravity (welding positions PA–PE per ISO 6947, or reoriented by a positioner). |
| `target_geometry` | [Document](../elements/Document.md) (inlined) | 0..1 |  | The CAD model or drawing of the intended part, with nominal dimensions.<br><small>Mappings: broad `obo:IAO_0000310`</small> |
| `bead_sequence` | `string` | 0..1 |  | Order in which beads and layers are deposited, when not given by the toolpath program.<br><small>Mappings: broad `obo:IAO_0000007`</small> |

### MultiMaterialDesignMixin

[schema reference](../elements/MultiMaterialDesignMixin.md)

Design of functionally graded and multi-material builds.

Used by: [DEDProcedure](#dedprocedure), [PBFProcedure](#pbfprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `gradient_direction` | [GradientDirectionEnum](#gradientdirectionenum) | 0..1 |  | Direction in which the composition changes (along the build direction, along the scan direction, radial). |
| `gradient_profile` | [GradientProfileEnum](#gradientprofileenum) | 0..1 |  | How the composition changes (direct switch, steps, linear, non-linear, via interlayer). |
| `composition_step` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Change of the designed composition from one layer block to the next.<br><small>Mappings: broad `pmd:PMD_0020102`</small> |
| `layers_per_composition` | `integer` | 0..1 |  | Number of layers deposited with each designed composition. |
| `interlayer_material` | [Material](core.md#material) (ref.) | 0..1 |  | A material inserted between two materials to avoid brittle phases (powder layers, sheet).<br><small>Mappings: broad `obo:OBI_0000293`</small> |
| `designed_composition_profile` | [Document](../elements/Document.md) (inlined) | 0..1 |  | The intended composition per layer block; the setpoint against which measured profiles are compared.<br><small>Mappings: broad `pmd:PMD_0000551`</small> |
| `gradient_representation` | [GradientRepresentationEnum](#gradientrepresentationenum) | 0..1 |  | How the designed material distribution is represented (table of layer blocks, gradation law, voxel model, function of position). |
| `gradation_law` | [GradationLawEnum](#gradationlawenum) | 0..1 |  | Mathematical law of a continuous gradient (linear, power law, exponential, sigmoid), with its parameters in gradation_exponent. |
| `gradation_exponent` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Parameter of the gradation law (e.g. the exponent of a power-law gradient). |
| `designed_distribution_file` | [Document](../elements/Document.md) (inlined) | 0..1 |  | File holding a voxel or function representation of the designed material distribution, with its resolution.<br><small>Mappings: broad `obo:IAO_0000310`</small> |
| `gradient_design_basis` | [Derivation](core.md#derivation) (inlined) | 0..1 |  | How the composition path was chosen (e.g. CALPHAD calculation with software and database, phase fields avoided, intermediate compositions or interlayers).<br><small>Mappings: related `pmd:PMD_0000933`</small> |

### ArcSourceSettingsMixin

[schema reference](../elements/ArcSourceSettingsMixin.md)

Arc settings.

Used by: [WAAMProcedure](#waamprocedure), [LayerBlock](#layerblock).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `arc_process_variant` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Process variant and metal transfer or arc mode as named by the power source (e.g. CMT+P, coldArc, STT, pulsed GTAW), mapped to a vendor-neutral class.<br><small>Mappings: broad `pmd:PMD_0000008`</small> |
| `synergic_program` | `string` | 0..1 |  | Identifier of the synergic characteristic line or job (e.g. "coldArcJob 67"); meaningful only with the firmware or database version of the power source.<br><small>Mappings: broad `obo:IAO_0020000`</small> |
| `arc_current` | [Quantity](core.md#quantity) (inlined) | 0..* | `A` | Arc (welding) current setpoint or reported value; the value role must be stated.<br><small>Mappings: broad `pmd:PMD_0080012`</small> |
| `arc_voltage` | [Quantity](core.md#quantity) (inlined) | 0..* | `V` | Arc voltage setpoint or reported value, with the measuring points when measured.<br><small>Mappings: broad `pmd:PMD_0000619`</small> |
| `arc_length_correction` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Arc-length correction of a synergic power source, a device-specific relative setting. |
| `pulse_peak_current` | [Quantity](core.md#quantity) (inlined) | 0..* | `A` | Peak current of a pulsed arc.<br><small>Mappings: broad `pmd:PMD_0080012`</small> |
| `pulse_base_current` | [Quantity](core.md#quantity) (inlined) | 0..* | `A` | Base (background) current of a pulsed arc.<br><small>Mappings: broad `pmd:PMD_0080012`</small> |
| `pulse_frequency` | [Quantity](core.md#quantity) (inlined) | 0..* | `Hz` | Pulse frequency of a pulsed arc.<br><small>Mappings: close `pmd:PMD_0025007`</small> |
| `pulse_peak_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `ms` | Duration of the peak phase of one pulse (or the peak-time ratio).<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `waveform_file` | [Document](../elements/Document.md) (inlined) | 0..1 |  | Waveform definition or export of the power source when the pulse settings are not separable.<br><small>Mappings: broad `obo:IAO_0000310`</small> |
| `polarity` | [PolarityEnum](#polarityenum) | 0..1 |  | Electrode polarity (DCEP, DCEN, AC, variable polarity). |
| `contact_tip_to_work_distance` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Distance between contact tip and workpiece (stick-out), setpoint or ramp; state which reference distance is meant.<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `tungsten_electrode` | `string` | 0..1 |  | Tungsten electrode type (alloying, e.g. 2 % thoriated) and tip preparation of a GTAW or plasma torch. |
| `arc_length` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Distance between electrode tip and workpiece surface in GTAW and plasma processes.<br><small>Mappings: broad `pmd:PMD_0040001`</small> |
| `plasma_gas` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Plasma (orifice) gas of a plasma arc torch.<br><small>Mappings: broad `pmd:PMD_0020289`</small> |
| `plasma_gas_flow_rate` | [Quantity](core.md#quantity) (inlined) | 0..* | `L/min` | Flow rate of the plasma gas, separate from the shielding gas.<br><small>Mappings: broad `pmd:PMD_0020226`</small> |

### LaserSourceSettingsMixin

[schema reference](../elements/LaserSourceSettingsMixin.md)

Laser settings. Source and optics hardware are equipment facts (equipment term file).

Used by: [LayerBlock](#layerblock), [LaserDEDProcedure](#laserdedprocedure), [PBFProcedure](#pbfprocedure), [ExposureParameterSet](#exposureparameterset).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `laser_power` | [Quantity](core.md#quantity) (inlined) | 0..* | `W` | Laser power setpoint (nominal); per layer block or per material when it varies.<br><small>Mappings: close `pmd:PMD_0080016`</small> |
| `laser_spot_diameter` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Diameter of the beam on the workpiece surface (or at focus), with the definition used.<br><small>Mappings: broad `pmd:PMD_0050051`</small> |
| `spot_definition` | [SpotDefinitionEnum](#spotdefinitionenum) | 0..* |  | Criterion and plane of the stated spot diameter (1/e², D86, FWHM, nominal; at focus or on the surface). |
| `focus_offset` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Signed distance between the laser focal plane and the workpiece surface, with the sign convention (positive = focus above the surface).<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `beam_intensity_profile` | [BeamProfileEnum](#beamprofileenum) | 0..1 |  | Intensity distribution of the beam in the working plane (Gaussian, top-hat, TEM00, ring). |
| `laser_pulse_energy` | [Quantity](core.md#quantity) (inlined) | 0..* | `J` | Energy of one laser pulse (pulsed sources).<br><small>Mappings: broad `pmd:PMD_0020142`</small> |
| `laser_pulse_duration` | [Quantity](core.md#quantity) (inlined) | 0..* | `ms` | Duration of one laser pulse.<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `laser_pulse_frequency` | [Quantity](core.md#quantity) (inlined) | 0..* | `Hz` | Repetition frequency of the laser pulses.<br><small>Mappings: close `pmd:PMD_0025007`</small> |

### ElectronBeamSettingsMixin

[schema reference](../elements/ElectronBeamSettingsMixin.md)

Electron-beam settings.

Used by: [LayerBlock](#layerblock), [ElectronBeamDEDProcedure](#electronbeamdedprocedure), [PBFProcedure](#pbfprocedure), [ExposureParameterSet](#exposureparameterset).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `accelerating_voltage` | [Quantity](core.md#quantity) (inlined) | 0..* | `kV` | Accelerating voltage of an electron beam.<br><small>Mappings: broad `pmd:PMD_0000619`</small> |
| `beam_current` | [Quantity](core.md#quantity) (inlined) | 0..* | `mA` | Electron-beam current.<br><small>Mappings: broad `pmd:PMD_0080012`</small> |
| `beam_spot_diameter` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Diameter of the electron-beam spot on the workpiece.<br><small>Mappings: broad `pmd:PMD_0050051`</small> |
| `beam_deflection_frequency` | [Quantity](core.md#quantity) (inlined) | 0..* | `Hz` | Frequency of the beam deflection (sweep or oscillation), with its pattern.<br><small>Mappings: close `pmd:PMD_0025007`</small> |
| `chamber_pressure` | [Quantity](core.md#quantity) (inlined) | 0..* | `Pa` | Pressure in the build chamber during deposition (vacuum level).<br><small>Mappings: broad `pmd:PMD_0000896`</small> |

### PowderBedSettingsMixin

[schema reference](../elements/PowderBedSettingsMixin.md)

Settings that exist only in powder bed processes — recoating, platform temperature, scan-field geometry, layer preheating, gas flow.

Used by: [MaterialExtrusionProcedure](#materialextrusionprocedure), [PBFProcedure](#pbfprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `recoater_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm/s` | Speed of the recoater blade, roller or rake while spreading a layer.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `powder_dosing_factor` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Powder supplied per layer relative to the layer volume (dosing factor), or the dosing-piston step. |
| `recoating_passes` | `integer` | 0..1 |  | Number of recoater passes per layer (single or double recoating). |
| `build_platform_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature at which the build platform is held during the whole build (platform heating, or EB build temperature).<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `scan_field_size` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Edge length of an island (chessboard field) or width of a stripe.<br><small>Mappings: broad `pmd:PMD_0040001`</small> |
| `initial_scan_rotation` | [Quantity](core.md#quantity) (inlined) | 0..* | `deg` | Angle of the scan vectors in the first layer relative to the part or platform axes (e.g. 45°); the increment per layer is layer_rotation_angle.<br><small>Mappings: broad `pmd:PMD_0001035`</small> |
| `contour_count` | `integer` | 0..1 |  | Number of contour passes per layer (with their offsets in the exposure parameter sets). |
| `layer_preheat_stages` | [ExposureParameterSet](#exposureparameterset) (inlined) | 0..* |  | EB-PBF preheat scans per layer (e.g. Preheat I over the bed, Preheat II over melt areas plus a margin), with defocus, current and speed. |
| `gas_flow_velocity` | [Quantity](core.md#quantity) (inlined) | 0..* | `m/s` | Velocity (and direction) of the inert gas cross-flow over the powder bed.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |

### AtmosphereSettingsMixin

[schema reference](../elements/AtmosphereSettingsMixin.md)

Shielding gas, gas flows, purity and atmosphere limits of a deposition plan.

Used by: [DEDProcedure](#dedprocedure), [LayerBlock](#layerblock), [PBFProcedure](#pbfprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `shielding_gas` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Shielding gas composition or trade name, resolved to a composition.<br><small>Mappings: broad `pmd:PMD_0020289`</small> |
| `shielding_gas_flow_rate` | [Quantity](core.md#quantity) (inlined) | 0..* | `L/min` | Shielding gas flow rate setpoint, with how it is set (flowmeter or mass-flow controller).<br><small>Mappings: broad `pmd:PMD_0020226`</small> |
| `gas_purity` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Purity or grade of a process gas, as volume fraction of the main component.<br><small>Mappings: broad `pmd:PMD_0020104`</small> |
| `gas_postflow_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `s` | Time the shielding gas keeps flowing after the heat source is switched off.<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `oxygen_limit` | [Quantity](core.md#quantity) (inlined) | 0..* | `[ppm]` | Maximum oxygen content of the build atmosphere allowed to start or continue the deposition.<br><small>Mappings: broad `pmd:PMD_0020104`</small> |
| `moisture_limit` | [Quantity](core.md#quantity) (inlined) | 0..* | `[ppm]` | Maximum water-vapour content of the build atmosphere (glove-box set-ups).<br><small>Mappings: broad `pmd:PMD_0020104`</small> |
| `build_environment` | [BuildEnvironmentEnum](#buildenvironmentenum) | 0..1 |  | Kind of build atmosphere used in the run (vacuum, inert chamber, glove box, local shielding only, ambient). |
| `additional_shielding` | `string` | 0..1 |  | Shielding beyond the torch or nozzle gas (trailing shield, extra gas jets, chamber purge procedure). |
| `gas_supply_pressure` | [Quantity](core.md#quantity) (inlined) | 0..* | `bar` | Supply pressure of a process gas.<br><small>Mappings: broad `pmd:PMD_0000896`</small> |

### ThermalManagementSettingsMixin

[schema reference](../elements/ThermalManagementSettingsMixin.md)

Interpass control, dwell, preheat and cooling settings of a deposition plan.

Used by: [DEDProcedure](#dedprocedure), [LayerBlock](#layerblock).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `interpass_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Target interpass temperature, with tolerance as lower and upper bound.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `interlayer_dwell_logic` | [DwellLogicEnum](#dwelllogicenum) | 0..1 |  | How the wait between layers is decided (fixed time, temperature-triggered, scheduled, continuous, consequence of the build job). |
| `interlayer_dwell_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `s` | Fixed dwell time between layers when the dwell logic is fixed_time.<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `preheat_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Substrate temperature at the start of the deposition; room temperature states "no preheat".<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `coolant_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Setpoint temperature of the coolant of a cooled build platform or stage.<br><small>Mappings: broad `hto:HTO_0000006`</small> |
| `substrate_insulation` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Passive thermal boundary under the substrate (insulating material and thickness). |

### WireFeedSettingsMixin

[schema reference](../elements/WireFeedSettingsMixin.md)

Wire-feed settings for arc, laser-wire and electron-beam wire processes.

Used by: [WAAMProcedure](#waamprocedure), [LayerBlock](#layerblock), [LaserDEDProcedure](#laserdedprocedure), [ElectronBeamDEDProcedure](#electronbeamdedprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `wire_feed_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `m/min` | Wire feed speed setpoint; per layer block or along the path when it varies.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `wire_feed_angle` | [Quantity](core.md#quantity) (inlined) | 0..* | `deg` | Angle between the wire and the beam or torch axis (or the substrate), for non-consumable-electrode processes.<br><small>Mappings: broad `pmd:PMD_0001035`</small> |
| `wire_feed_direction` | [WireFeedDirectionEnum](#wirefeeddirectionenum) | 0..1 |  | Side from which the wire enters the melt pool relative to the travel direction (front, back, side, coaxial). |
| `wire_tip_position` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Position of the wire tip relative to the heat source or the surface (e.g. torch–wire end 6 mm, surface–wire tip 10 mm), with the reference stated.<br><small>Mappings: broad `pmd:PMD_0000141`</small> |

### PowderFeedSettingsMixin

[schema reference](../elements/PowderFeedSettingsMixin.md)

Powder-feed and nozzle-gas settings for laser powder DED.

Used by: [LayerBlock](#layerblock), [LaserDEDProcedure](#laserdedprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `powder_feed_rate` | [Quantity](core.md#quantity) (inlined) | 0..* | `g/min` | Powder mass flow into the nozzle; role specified when set in g/min, derived when converted from a device setpoint via a calibration.<br><small>Mappings: close `pmd:PMD_0080014`</small> |
| `powder_feeder_setpoint` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Setpoint as entered at the feeder, in device units (rpm, r/min, rad/min, impeller voltage, %).<br><small>Mappings: close `hto:HTO_0000032`</small> |
| `feeder_calibration` | [DeviceConfiguration](core.md#deviceconfiguration) (ref.) | 0..1 |  | The feeder configuration with the calibration that converts the setpoint into mass flow (date, curve, method).<br><small>Mappings: related `pmd:PMD_0001039`</small> |
| `carrier_gas` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Gas that transports the powder to the nozzle (Ar, He).<br><small>Mappings: broad `pmd:PMD_0020289`</small> |
| `carrier_gas_flow_rate` | [Quantity](core.md#quantity) (inlined) | 0..* | `L/min` | Flow rate of the carrier gas, per feeder when there are several.<br><small>Mappings: broad `pmd:PMD_0020226`</small> |
| `secondary_gas_flow_rate` | [Quantity](core.md#quantity) (inlined) | 0..* | `L/min` | Flow rate of the secondary gas that focuses the powder stream.<br><small>Mappings: broad `pmd:PMD_0020226`</small> |
| `optics_protection_gas_flow_rate` | [Quantity](core.md#quantity) (inlined) | 0..* | `L/min` | Flow rate of the gas that protects the optics or cover glass.<br><small>Mappings: broad `pmd:PMD_0020226`</small> |
| `working_distance` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Distance between the nozzle (stated reference point) and the workpiece surface during deposition.<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `powder_focus_offset` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Signed distance between the powder-stream focus and the workpiece surface.<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `powder_spot_diameter` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Diameter of the powder stream at the working plane, with the definition used (e.g. luminosity limits).<br><small>Mappings: broad `pmd:PMD_0050051`</small> |

## Vocabularies

Enumerations of this module. A slot with an enumeration as range accepts only these values. A term slot (range `DefinedTerm`) with *values:* recommends them but stays open: give `id` and `title` of the term. Every value of an attribute-type vocabulary has the IRI `dp_mse_vocab:<value>`; use it as `type` of a generic attribute.

### BeamProfileEnum

Intensity distribution of the beam in the working plane.

Used by: `beam_intensity_profile`.

| Value | Description |
|---|---|
| `gaussian` |  |
| `top_hat` | Flat-top intensity distribution. |
| `tem00` | Fundamental transverse mode. |
| `ring` | Ring (donut) intensity distribution. |

### BuildEnvironmentEnum

Kind of build atmosphere used in the run.

Used by: `build_environment`.

| Value | Description |
|---|---|
| `vacuum` |  |
| `inert_chamber` | Closed chamber flooded with inert gas. |
| `glove_box` | Glove box with gas purification. |
| `local_shielding_only` | Shielding by torch or nozzle gas only. |
| `ambient` | No shielding. |

### BuildJobLayoutEnum

How several parts share the build.

Used by: `build_job_layout`.

| Value | Description |
|---|---|
| `single_part` |  |
| `in_series` | Several parts built one after another. |
| `in_parallel_interleaved` | Several parts built in parallel with interleaved layers. |

### ControlModeEnum

Whether the deposition runs open loop or closed loop.

Used by: `control_mode`.

| Value | Description |
|---|---|
| `open_loop` | Settings are fixed in advance. |
| `closed_loop` | A controller adjusts a setting from a measured process output. |

### ControllerStructureEnum

Structures of controllers in closed-loop deposition.

Used by: `controller_structure`.

| Value | Description |
|---|---|
| `pid_controller` | Proportional, integral and derivative action on the control error, or a subset of them (P, PI). |
| `state_feedback_controller` | Feedback of the (estimated) state, with a prefilter or an integral extension for reference tracking. |
| `model_predictive_controller` | Optimises the future inputs over a horizon with a process model, often with a disturbance model for offset-free tracking (MPC, GPC). |
| `backstepping_controller` | Nonlinear controller built step by step from Lyapunov functions of subsystems. |

### DepositionAttributeTypeEnum

Types for the generic attributes of deposition plans and runs: arc details, derived energy inputs, construction-scale spraying and extrusion, consumption figures.

| Value | Description | Kind | Typical unit | Mappings |
|---|---|---|---|---|
| `upslope_time` | Time over which the current rises to its process value after ignition. | quantity | s | close `hto:HTO_0000008` |
| `downslope_time` | Time over which the current falls at the end of a bead (crater fill). | quantity | s | close `hto:HTO_0000008` |
| `arc_start_settings` | Ignition and end-of-bead settings (ignition length or energy, crater-fill length, end current). | quantity |  |  |
| `electrode_diameter` | Diameter of the tungsten electrode. | quantity | mm | broad `pmd:PMD_0050051` |
| `gas_cup_size` | Inner diameter of the gas cup of a GTAW torch. | quantity | mm | broad `pmd:PMD_0050051` |
| `line_energy` | Energy input per unit path length — P/v, or η·U·I/v for arcs with the assumed efficiency η. | quantity | J/mm | broad `pmd:PMD_0020142` |
| `area_energy_density` | Energy input per unit area — P/(v·d) with d the beam diameter or a measured track width (state which). | quantity | J/mm² | broad `pmd:PMD_0020142` |
| `volume_energy_density` | Energy input per unit volume — P/(v·h·t) with hatch distance h and layer thickness t. | quantity | J/mm³ | related `pmd:PMD_0080089` |
| `powder_specific_energy` | Combined parameter S = P/(v·g) with powder feed rate g, used to compare laser DED parameter sets. | quantity | W·min²/(g·mm) |  |
| `filament_diameter` | Nominal diameter of the filament (feedstock lot attribute). | quantity | mm | broad `pmd:PMD_0050051` |
| `concrete_volume_flow` | Volume flow of concrete to the nozzle. | quantity | L/min | broad `pmd:PMD_0020226` |
| `air_volume_flow` | Volume flow of the spraying air. | quantity | m³/h | broad `pmd:PMD_0020226` |
| `accelerator_dosage` | Dosage of set accelerator added at the nozzle. | quantity | % of binder mass | broad `pmd:PMD_0020102` |
| `layer_inclination_angle` | Inclination of the layer plane against the horizontal. | quantity | ° | broad `pmd:PMD_0001035` |
| `mix_design` | Recipe of the printed material (constituents and their proportions, e.g. kg/m³ of concrete). | quantity |  | close `pmd:PMD_0060008` |
| `deposition_rate` | Deposited mass per time of the run. | quantity | kg/h | broad `pmd:PMD_0080014` |
| `energy_consumption` | Electrical energy consumed by the step (input for cumulative energy demand). | quantity | kWh | broad `pmd:PMD_0020142` |
| `gas_consumption` | Volume of process gas consumed by the step. | quantity | L | broad `pmd:PMD_0020150` |

### DepositionOrientationEnum

Orientation of the deposition relative to gravity.

Used by: `deposition_orientation`.

| Value | Description |
|---|---|
| `pa_flat` | Welding position PA (flat) per ISO 6947. |
| `pb_horizontal_vertical` | Welding position PB per ISO 6947. |
| `pc_horizontal` | Welding position PC per ISO 6947. |
| `pd_horizontal_overhead` | Welding position PD per ISO 6947. |
| `pe_overhead` | Welding position PE per ISO 6947. |
| `pf_vertical_up` | Welding position PF per ISO 6947 [claude]. |
| `pg_vertical_down` | Welding position PG per ISO 6947 [claude]. |
| `reoriented_by_positioner` | The part is reoriented by a positioner during the build. |

### DepositionStrategyEnum

Deposition pattern or scan strategy.

Used by: `deposition_strategy`.

| Value | Description |
|---|---|
| `unidirectional` | All tracks in the same direction. |
| `bidirectional` | Alternating direction from track to track or layer to layer (also called meander or zigzag hatching). |
| `zigzag_with_return` | Deposition in one direction, return without deposition. |
| `closed_loop` | Closed path with the same start and end point. |
| `continuous_spiral` | One continuous spiral path without layer changes. |
| `oscillation` | Weaving motion across the travel direction. |
| `parallel_overlapping_beads` | Several overlapping beads per layer. |
| `contour_plus_infill` | Contour tracks followed by infill tracks. |
| `cross_hatch` | Hatch direction rotated between layers. |

### DwellLogicEnum

How the wait between layers is decided.

Used by: `interlayer_dwell_logic`.

| Value | Description |
|---|---|
| `fixed_time` | Wait a fixed time between layers. |
| `temperature_triggered` | Wait until the interpass temperature is reached. |
| `scheduled_per_layer` | A per-layer schedule, e.g. computed by a model; held in the toolpath program. |
| `continuous` | No dwell (continuous path). |
| `build_job_consequence` | The wait follows from the build job (e.g. other parts are built in between). |

### FeedRoleEnum

Role of the stream.

Used by: `feed_role`.

| Value | Description |
|---|---|
| `single` | The only stream. |
| `lead_wire` | Leading wire of a tandem set-up. |
| `trail_wire` | Trailing wire of a tandem set-up. |
| `primary_powder` |  |
| `secondary_powder` |  |

### GradationLawEnum

Mathematical law of a continuous gradient, with its parameters in gradation_exponent.

Used by: `gradation_law`.

| Value | Description |
|---|---|
| `linear` |  |
| `power_law` |  |
| `exponential` |  |
| `sigmoid` |  |

### GradientDirectionEnum

Direction in which the composition changes.

Used by: `gradient_direction`.

| Value | Description |
|---|---|
| `along_build_direction` |  |
| `along_scan_direction` |  |
| `radial` |  |

### GradientProfileEnum

How the composition changes.

Used by: `gradient_profile`.

| Value | Description |
|---|---|
| `direct_switch` | Abrupt change from one material to the next. |
| `steps` | Stepwise change in composition. |
| `linear` |  |
| `non_linear` |  |
| `via_interlayer` | Change through an inserted interlayer material. |

### GradientRepresentationEnum

How the designed material distribution is represented.

Used by: `gradient_representation`.

| Value | Description |
|---|---|
| `layer_block_table` | Table of layer blocks with their compositions. |
| `gradation_law` | A mathematical law (see gradation_law). |
| `voxel_model` |  |
| `function_of_position` |  |

### PolarityEnum

Electrode polarity.

Used by: `polarity`.

| Value | Description |
|---|---|
| `dcep` | Direct current, electrode positive. |
| `dcen` | Direct current, electrode negative. |
| `ac` | Alternating current. |
| `variable_polarity` |  |

### RegionKindEnum

Region of the part the set applies to.

Used by: `region_kind`.

| Value | Description |
|---|---|
| `contour` |  |
| `infill` | Infill or bulk. |
| `support` |  |
| `up_skin` |  |
| `down_skin` |  |
| `preheat` | Preheat scans (EB-PBF). |
| `multibeam_contour` | Contour exposed by a second beam (MultiBeam). |

### SlicingMethodEnum

Ways of dividing a part into layers.

Used by: `slicing_method`.

| Value | Description |
|---|---|
| `planar_slicing` | Parallel planar layers of constant height along one build direction. |
| `adaptive_slicing` | Parallel planar layers whose height varies with the local geometry. |
| `multi_direction_slicing` | The part is split into sub-volumes, each sliced in planar layers along its own build direction. |
| `curved_layer_slicing` | Non-planar layers, from offset surfaces of the part or from a model mapped onto a plane, sliced and mapped back. |

### SpotDefinitionEnum

Criterion and plane of the stated spot diameter.

Used by: `spot_definition`.

| Value | Description |
|---|---|
| `one_over_e_squared` | Diameter at 1/e² of the peak intensity. |
| `d86` | Diameter containing 86 % of the power. |
| `fwhm` | Full width at half maximum. |
| `nominal` | Nominal value without stated criterion. |
| `at_focus` | Stated at the focal plane. |
| `on_surface` | Stated on the workpiece surface. |

### SupportTypeEnum

Kind of support.

Used by: `support_type`.

| Value | Description |
|---|---|
| `cone` |  |
| `block` |  |
| `lattice` |  |
| `tree` |  |
| `line` |  |

### WireFeedDirectionEnum

Side from which the wire enters the melt pool relative to the travel direction.

Used by: `wire_feed_direction`.

| Value | Description |
|---|---|
| `front` | Wire enters ahead of the heat source. |
| `back` | Wire enters behind the heat source. |
| `side` |  |
| `coaxial` |  |

<!-- END GENERATED REFERENCE -->
