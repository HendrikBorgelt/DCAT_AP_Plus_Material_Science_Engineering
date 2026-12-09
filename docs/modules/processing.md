# Processing module

The processing module holds the plans of the other steps of a process chain, before and after deposition:

- heat treatment, including case hardening, debinding and sintering;
- machining and grinding, with cutting tools, grinding wheels and dressing;
- hot forming and co-extrusion, centrifugal casting, powder metallurgy and foam production;
- surface treatment: peening, deep rolling, texturing, grinding variants, coating;
- feedstock preparation (blending, milling, sieving, drying) and specimen preparation (extraction, grinding and polishing, mounting, etching).

Schema file: `src/dp_mse/schema/dp_mse_processing.yaml`.

## Every step is a ManufacturingProcess

The module defines **procedures, not activities**. A heat treatment, a milling operation or the cutting of specimens is recorded as a [`ManufacturingProcess`](core.md#manufacturingprocess). Its `realized_plan` is a run node of the matching procedure, with `record_type` naming the class ([pattern 1](../design-patterns.md#pattern-1-the-process-step)):

```yaml
id: ex:run/heat-treatment-2026-002
title: ["Stress relief of wall 2026-002"]
type: {id: ex:vocab/stress-relief-annealing, title: "stress relief annealing"}
used_workpiece: [ex:workpiece/wall-2026-002]
generated_item: [ex:workpiece/wall-2026-002-sr]
realized_plan:
  record_type: HeatTreatmentProcedure
  id: ex:run/heat-treatment-2026-002/procedure
  title: "Stress relief as run"
  based_on: ex:sop/stress-relief-600c-v1
```

Most of these steps change the material, so they generate a **new workpiece record** `derived_from` the one they used ([pattern 4](../design-patterns.md#pattern-4-process-chains-and-material-states)).

```mermaid
classDiagram
  direction LR
  class Procedure
  class HeatTreatmentProcedure
  class DebindingSinteringProcedure
  class HeatTreatmentSegment
  class CaseHardeningSpecification
  class MachiningProcedure
  class GrindingProcedure
  class GrindingWheel
  class DressingSpecification
  class Tool
  class CuttingTool
  class SurfaceTreatmentProcedure
  class SpecimenPreparationProcedure
  class FeedstockPreparationProcedure

  Procedure <|-- HeatTreatmentProcedure
  HeatTreatmentProcedure <|-- DebindingSinteringProcedure
  HeatTreatmentProcedure *-- "*" HeatTreatmentSegment : treatment_segments
  HeatTreatmentProcedure *-- "0..1" CaseHardeningSpecification : case_hardening
  Procedure <|-- MachiningProcedure
  Procedure <|-- GrindingProcedure
  GrindingProcedure *-- "0..1" GrindingWheel : grinding_wheel
  GrindingProcedure *-- "0..1" DressingSpecification : dressing
  Tool <|-- CuttingTool
  Procedure <|-- SurfaceTreatmentProcedure
  Procedure <|-- SpecimenPreparationProcedure
  Procedure <|-- FeedstockPreparationProcedure
```

The other procedures are not drawn: hot forming, co-extrusion, centrifugal casting, powder metallurgy and foam production. They are flat classes `is_a Procedure` with their own settings.

## Heat treatment as a sequence of segments

A heat treatment is an **ordered list** of `HeatTreatmentSegment` entries, and the order of the list is the order of the treatment. Each segment has:

- a kind (`heating`, `holding`, `cooling`, `quenching`);
- a target temperature, a rate, a holding time and a cooling medium.

[`HeatTreatmentProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/HeatTreatmentProcedure-001.yaml) shows solution annealing and ageing of 17-4PH (H900) in six segments. The procedure also records:

- `treatment_designation`, e.g. "H900";
- `furnace_atmosphere`;
- `treatment_load`: whether the whole part, a section or individual specimens were treated. This decides which record gets the new state;
- for case hardening, `case_hardening`: the specified outcome (variant, case depth with its threshold hardness, target surface hardness). The time-temperature schedule stays in the segments.

`DebindingSinteringProcedure` is a heat treatment with a debinding stage first: method, atmosphere, temperature and expected shrinkage.

## Machining, grinding and their tools

`MachiningProcedure` names the `machining_kind` (face milling, slot milling, turning, hard turning, skive hobbing, weld re-contouring, …). It records how the part was held (`fixturing`), how it was re-located after deposition (`relocation_method`) and its temperature at the start. The **cutting parameters** are generic attributes typed from [ProcessingAttributeTypeEnum](#processingattributetypeenum): `cutting_speed`, `feed_per_tooth`, `feed_per_revolution`, `depth_of_cut`, `width_of_cut`, `milling_mode`, `coolant_type`. They are therefore matched by type when a run changes them ([pattern 5](../design-patterns.md#pattern-5-named-settings-and-generic-attributes)).

The **cutting tool** is not part of the procedure. It is a registry record, `CuttingTool` (a `Tool`), and the machining step references it with `used_tool`. It describes:

- the tool kind, diameter and number of cutting edges;
- the cutting material and coating;
- the measured edge radius and the geometry model;
- the tool's state at the start (new, reground, used);
- the exchange rule and the bending stiffness.

`GrindingProcedure` holds the grinding kinematics, the coolant supply and two parts of its own:

- the `GrindingWheel`: abrasive, grain size, concentration, bond, shape and dimensions;
- the `DressingSpecification`: dressing tool, depth, feed, speed and interval.

## Preparing feedstock and specimens

- **`FeedstockPreparationProcedure`** blends, mills, sieves or dries powders. `blend_verification` points to the activity that checked the result, e.g. a composition analysis.
- **`SpecimenPreparationProcedure`** covers how specimens and sections are made:
    - extraction method and material removed;
    - grinding and polishing sequence;
    - mounting;
    - etchant and etching time, or electrolytic voltage.

  Where and in which orientation a specimen was taken is recorded on the [`Specimen`](core.md#specimen) itself.

---

!!! abstract "Reference"
    Everything below is generated from the schema: the classes of this module, grouped by kind, then its vocabularies. To change it, edit the schema and run `just gen-module-docs`.

<!-- BEGIN GENERATED REFERENCE -->

<!-- Generated by scripts/gen_module_docs.py from the schema and tests/data/valid/. Edit the schema, not this block. -->

## Classes at a glance

| Class | Kind | Description |
|---|---|---|
| [FoamProductionProcedure](#foamproductionprocedure) | plan | Plan of foam production by powder compact foaming or melt routes. |
| [CoExtrusionProcedure](#coextrusionprocedure) | plan | Plan of a co-extrusion of a hybrid profile. |
| [HotFormingProcedure](#hotformingprocedure) | plan | Plan of a hot-forming step in a hybrid process chain (die forging, cross-wedge rolling, extrusion). |
| [MachiningProcedure](#machiningprocedure) | plan | Plan of a milling, turning or re-contouring step inside a build or a process chain. |
| [GrindingProcedure](#grindingprocedure) | plan | Plan of a grinding step or grinding test. |
| [CentrifugalCastingProcedure](#centrifugalcastingprocedure) | plan | Plan of centrifugal casting of a graded composite. |
| [PowderMetallurgyProcedure](#powdermetallurgyprocedure) | plan | Plan of a powder-metallurgy route (pressing and sintering, spark plasma sintering, oil impregnation). |
| [SurfaceTreatmentProcedure](#surfacetreatmentprocedure) | plan | Plan of a surface treatment of a functional surface (shot peening, micro peening, deep rolling, microtexturing, finishing to a target roughness, thin coatings). |
| [FeedstockPreparationProcedure](#feedstockpreparationprocedure) | plan | Plan of a feedstock preparation step — blending, milling, sieving, drying or baking — that produces a new material lot. |
| [SpecimenPreparationProcedure](#specimenpreparationprocedure) | plan | Plan of specimen extraction, machining and metallographic preparation. |
| [HeatTreatmentProcedure](#heattreatmentprocedure) | plan | Plan of a heat treatment as an ordered list of segments, aligned with the recipes of the PMDco heat-treatment ontology (HTO). |
| [DebindingSinteringProcedure](#debindingsinteringprocedure) | plan | Plan of the debinding and sintering steps of sinter-based AM (metal FFF, binder jetting). |
| [CuttingTool](#cuttingtool) | registry record | A cutting tool in the tool list. |
| [GrindingWheel](#grindingwheel) | part of a record | Inlined specification of a grinding wheel, as given by the wheel designation. |
| [DressingSpecification](#dressingspecification) | part of a record | Inlined record of how the wheel was trued and dressed. |
| [CaseHardeningSpecification](#casehardeningspecification) | part of a record | Specification of a case-hardening treatment inlined in a HeatTreatmentProcedure; the time–temperature schedule stays in the heat-treatment segments. |
| [HeatTreatmentSegment](#heattreatmentsegment) | part of a record | One segment of a heat-treatment recipe. |

**How to read the tables:**
- *Card.* `0..1` = optional, one value; `0..*` = optional, a list; `1` = required; *rec.* = recommended.
- *Range* (ref.) = give the IRI of a record kept elsewhere (usually the registry); (inlined) = write the record in place. *values:* names the vocabulary of a term slot.
- *Unit* is the typical unit (UCUM code) as a hint for forms; every value states its own unit (QUDT) in the record.
- *(narrowed)* marks an inherited slot whose range or cardinality the class restricts.

## Plans: procedures and configurations

Templates (standard procedures, standard configurations) and the run nodes based on them.

### FoamProductionProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/FoamProductionProcedure.md)

Plan of foam production by powder compact foaming or melt routes.

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `precursor_consolidation` | [ConsolidationEnum](#consolidationenum) | 0..1 |  | How the foamable precursor was consolidated (cold isostatic pressing, extrusion, hot pressing, powder rolling). |
| `precursor_relative_density` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Relative density of the consolidated precursor.<br><small>Mappings: broad `pmd:PMD_0000597`</small> |
| `blowing_agent` | [Material](core.md#material) (ref.) | 0..1 |  | The blowing agent lot (e.g. TiH₂), with its pre-treatment.<br><small>Mappings: broad `obo:OBI_0000293`</small> |
| `blowing_agent_content` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Content of blowing agent in the precursor.<br><small>Mappings: broad `pmd:PMD_0020102`</small> |
| `foaming_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Furnace or melt temperature during foaming.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `foaming_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `s` | Time the precursor is held at foaming temperature.<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `face_sheet_bonding` | [FaceSheetBondingEnum](#facesheetbondingenum) | 0..1 |  | How face sheets are joined to the foam core (co-extrusion, roll cladding, adhesive, in-situ foaming). |
| `based_on` *(narrowed)* | [FoamProductionProcedure](#foamproductionprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [FoamProductionProcedure](#foamproductionprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### CoExtrusionProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/CoExtrusionProcedure.md)

Plan of a co-extrusion of a hybrid profile.

<small>Mappings: broad `pmd:PMD_0000646`</small>

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `coextrusion_variant` | [CoExtrusionVariantEnum](#coextrusionvariantenum) | 0..1 |  | Variant of the process (direct co-extrusion of a composite billet, lateral angular co-extrusion with fed reinforcement). |
| `billet_preparation` | [BilletPreparationEnum](#billetpreparationenum) | 0..1 |  | How the composite billet was made (matrix cast around an insert, core inserted into a drilled billet, separate feeding). |
| `billet_preheat_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature to which the billet is preheated, with the holding time in billet_preheat_time.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `billet_preheat_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `h` | Holding time of the billet at preheat temperature.<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `tool_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature of the die or forming tool at the start of the process.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `container_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature of the extrusion container.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `ram_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm/s` | Ram speed of the press; a schedule when it changes during the stroke.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `extrusion_ratio` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Ratio of container to profile cross-section (value role derived, with the diameters used). |
| `reinforcement_content` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Volume fraction of the reinforcing element in the compound profile.<br><small>Mappings: close `pmd:PMD_0020104`</small> |
| `based_on` *(narrowed)* | [CoExtrusionProcedure](#coextrusionprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [CoExtrusionProcedure](#coextrusionprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### HotFormingProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/HotFormingProcedure.md)

Plan of a hot-forming step in a hybrid process chain (die forging, cross-wedge rolling, extrusion).

<small>Mappings: close `pmd:PMD_0000646`</small>

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `forming_kind` | [FormingKindEnum](#formingkindenum) | 0..1 |  | Kind of forming step (die forging, cross-wedge rolling, extrusion, rolling). |
| `workpiece_heating_method` | [HeatingMethodEnum](#heatingmethodenum) | 0..1 |  | How the workpiece is heated before forming (induction, furnace, conduction). |
| `forming_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Workpiece temperature at the start of forming (per material when a gradient is set).<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `maximum_forming_force` | [Quantity](core.md#quantity) (inlined) | 0..* | `kN` | Maximum force reached during forming (value role measured) or the press capacity used.<br><small>Mappings: broad `pmd:PMD_0020200`</small> |
| `transfer_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `s` | Time between leaving the heating or forming step and the next step (e.g. quench), during which the material cools or recrystallises.<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `based_on` *(narrowed)* | [HotFormingProcedure](#hotformingprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [HotFormingProcedure](#hotformingprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### MachiningProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/MachiningProcedure.md)

Plan of a milling, turning or re-contouring step inside a build or a process chain. Cutting parameters reuse cutting_speed, feed_per_tooth, depth_of_cut, width_of_cut, milling_mode and cutting_tool; clamping reuses fixturing.

<small>Mappings: close `pmd:PMD_0000822`</small>

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `machining_kind` | [MachiningKindEnum](#machiningkindenum) | 0..1 |  | Kind of machining (face, slot, side or ball-end milling; turning, hard turning, cryogenic turning; skive hobbing; re-contouring of welds). |
| `relocation_method` | `string` | 0..1 |  | How the part frame is found again after re-clamping (location pins, touch probe, face-milling a reference surface). |
| `workpiece_temperature_at_start` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature of the part when a machining step starts inside a hybrid build, with the waiting time since the last deposition.<br><small>Mappings: broad `pmd:PMD_0000967`</small> |
| `fixturing` | `string` | 0..1 |  | How the substrate is clamped or fixed (clamps and their positions, jig, isolation, cooled fixture). |
| `based_on` *(narrowed)* | [MachiningProcedure](#machiningprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [MachiningProcedure](#machiningprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

<details markdown="1">
<summary>Example: <code>MachiningProcedure-001.yaml</code></summary>

[`tests/data/valid/MachiningProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/MachiningProcedure-001.yaml)

```yaml
# Face milling of a deposited wall to its final height. The cutting parameters have no named
# slots: they are generic attributes typed from the processing vocabulary (dp_mse_vocab). The
# cutting tool is referenced by the machining step (used_tool), not by the procedure.
id: ex:sop/face-milling-wall-v1
title: "Face milling of deposited walls to final height"
template_version: "1"
template_status: active
machining_kind: face_milling
fixturing: "substrate plate clamped in a vice, wall vertical"
relocation_method: "touch probe on two reference faces of the substrate plate"
has_quantitative_attribute:
  - title: "cutting speed"
    type: {id: dp_mse_vocab:cutting_speed, title: "cutting speed"}
    value: 180
    unit: unit:M-PER-MIN
    has_quantity_type: quantitykind:Speed
  - title: "feed per tooth"
    type: {id: dp_mse_vocab:feed_per_tooth, title: "feed per tooth"}
    value: 0.08
    unit: unit:MilliM
    has_quantity_type: quantitykind:Length
  - title: "depth of cut"
    type: {id: dp_mse_vocab:depth_of_cut, title: "depth of cut"}
    value: 0.5
    unit: unit:MilliM
    has_quantity_type: quantitykind:Length
has_qualitative_attribute:
  - title: "coolant"
    type: {id: dp_mse_vocab:coolant_type, title: "coolant type"}
    value: "minimum quantity lubrication"
```

</details>

Also used in [`Registry-uc2-lathe-boring-bar.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc2-lathe-boring-bar.yaml).

### GrindingProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/GrindingProcedure.md)

Plan of a grinding step or grinding test. Wheel speed reuses cutting_speed and depth of cut reuses depth_of_cut.

<small>Mappings: close `pmd:PMD_0000823`</small>

Has every slot of [Procedure](core.md#procedure).

```mermaid
classDiagram
  direction LR
  Procedure <|-- GrindingProcedure
  GrindingProcedure *-- "0..1" GrindingWheel : grinding_wheel
  GrindingProcedure *-- "0..1" DressingSpecification : dressing
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `grinding_kinematics` | [GrindingKinematicsEnum](#grindingkinematicsenum) | 0..* |  | Kinematics of grinding (pendulum or creep-feed; surface, cylindrical, infeed or plunge; up or down grinding). |
| `grinding_wheel` | [GrindingWheel](#grindingwheel) (inlined) | 0..1 |  | The grinding wheel used, with its specification.<br><small>Mappings: related `pmd:PMD_0001998`</small> |
| `coolant_nozzles` | `string` | 0..1 |  | Number, kind and position of the coolant nozzles. |
| `coolant_flow_rate` | [Quantity](core.md#quantity) (inlined) | 0..* | `L/min` | Volume flow of coolant, per nozzle or in total.<br><small>Mappings: close `pmd:PMD_0020226`</small> |
| `coolant_jet_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `m/s` | Speed of the coolant jet at the nozzle exit.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `dressing` | [DressingSpecification](#dressingspecification) (inlined) | 0..1 |  | Truing and dressing of the wheel before or during the step. |
| `based_on` *(narrowed)* | [GrindingProcedure](#grindingprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [GrindingProcedure](#grindingprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### CentrifugalCastingProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/CentrifugalCastingProcedure.md)

Plan of centrifugal casting of a graded composite. Reinforcement particles are a Material lot (particle_size_range, mixing_ratio).

<small>Mappings: broad `pmd:PMD_0000906`</small>

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `casting_orientation` | [CastingOrientationEnum](#castingorientationenum) | 0..1 |  | Axis of mould rotation (horizontal or vertical). |
| `mould_rotation_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `{rev}/min` | Rotational speed of the mould (or the resulting G factor).<br><small>Mappings: broad `pmd:PMD_0025007`</small> |
| `pouring_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature of the melt when poured.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `mould_preheat_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature of the mould before pouring.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `pouring_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `s` | Duration of pouring (or pouring rate).<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `melt_treatment` | `string` | 0..1 |  | Melt preparation before casting (flux cover, degassing agent, stirring time and speed). |
| `mixing_ratio` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Share of each constituent in a blend.<br><small>Mappings: broad `pmd:PMD_0020102`</small> |
| `based_on` *(narrowed)* | [CentrifugalCastingProcedure](#centrifugalcastingprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [CentrifugalCastingProcedure](#centrifugalcastingprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### PowderMetallurgyProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/PowderMetallurgyProcedure.md)

Plan of a powder-metallurgy route (pressing and sintering, spark plasma sintering, oil impregnation). Compaction pressure and furnace atmosphere reuse existing terms.

<small>Mappings: close `pmd:PMD_0000934`</small>

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `powder_grade` | `string` | 0..1 |  | Trade or standard designation of the PM powder or material (e.g. a pre-alloyed grade, Sint-D31 per DIN 30910-4), with admixed elements. |
| `sintered_density` | [Quantity](core.md#quantity) (inlined) | 0..* | `g/cm3` | Density reached after sintering; the controlled variable of a PM route (value role nominal as specified, or measured).<br><small>Mappings: close `pmd:PMD_0000597`</small> |
| `sintering_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Target temperature of sintering.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `sintering_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `min` | Holding time at sintering temperature.<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `sintering_pressure` | [Quantity](core.md#quantity) (inlined) | 0..* | `MPa` | Pressure applied during pressure-assisted sintering (spark plasma sintering, hot pressing).<br><small>Mappings: broad `pmd:PMD_0000896`</small> |
| `impregnation_lubricant` | [Lubricant](core.md#lubricant) (ref.) | 0..1 |  | Lubricant with which the open porosity was impregnated, with the impregnation method.<br><small>Mappings: related `pmd:PMD_0025026`</small> |
| `furnace_atmosphere` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Atmosphere in the furnace (air, argon, vacuum, nitrogen).<br><small>Mappings: broad `pmd:PMD_0020289`</small> |
| `based_on` *(narrowed)* | [PowderMetallurgyProcedure](#powdermetallurgyprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [PowderMetallurgyProcedure](#powdermetallurgyprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### SurfaceTreatmentProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/SurfaceTreatmentProcedure.md)

Plan of a surface treatment of a functional surface (shot peening, micro peening, deep rolling, microtexturing, finishing to a target roughness, thin coatings). The kind of treatment reuses surface_treatment_kind; the duration reuses treatment_duration.

<small>Mappings: related `pmd:PMD_0000772`</small>

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `peening_media` | `string` | 0..1 |  | Material, size range and hardness of the shot or particles (e.g. stainless beads 0.09–0.3 mm, ≈ 470 HV; Ti grade 2, 5–35 µm).<br><small>Mappings: related `obo:OBI_0000293`</small> |
| `impact_velocity` | [Quantity](core.md#quantity) (inlined) | 0..* | `m/s` | Velocity of shot or particles at impact; set through the blast-wheel speed, or computed by flow simulation (value role derived, with the model).<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `peening_distance` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Distance from blast wheel or nozzle to the treated surface.<br><small>Mappings: broad `pmd:PMD_0000141`</small> |
| `peening_intensity` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Almen intensity of a peening process, with the strip type. |
| `peening_coverage` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Fraction of the surface covered by impacts.<br><small>Mappings: broad `pmd:PMD_0025036`</small> |
| `rolling_elements` | `string` | 0..1 |  | Number, material and diameter of the balls or rollers of a deep-rolling tool. |
| `rolling_pressure` | [Quantity](core.md#quantity) (inlined) | 0..* | `bar` | Pressure of a hydrostatic rolling tool (or the rolling force of a mechanical tool, stated which).<br><small>Mappings: broad `pmd:PMD_0000896`</small> |
| `rolling_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `m/min` | Surface speed during deep rolling.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `rolling_feed` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm/{rev}` | Feed per revolution during deep rolling.<br><small>Mappings: broad `pmd:PMD_0040001`</small> |
| `rolling_passes` | `integer` | 0..1 |  | Number of rolling passes over the same surface. |
| `texture_geometry` | `string` | 0..1 |  | Geometry of a microtexture (dimple length, width and depth; orientation to a reference direction; pattern and spacing). |
| `target_roughness` | [Quantity](core.md#quantity) (inlined) | 0..* | `um` | Roughness value the finishing must reach, with its parameter (e.g. Ra 0.14 µm required by a bearing test); value role nominal.<br><small>Mappings: broad `pmd:PMD_0020308`</small> |
| `grinding_variant` | [GrindingVariantEnum](#grindingvariantenum) | 0..1 |  | Grinding variant of the final surface (infeed or plunge grinding, longitudinal grinding), with the standard that requires it.<br><small>Mappings: broad `pmd:PMD_0000823`</small> |
| `coating_thickness` | [Quantity](core.md#quantity) (inlined) | 0..* | `um` | Thickness of a thin functional coating of the contact (e.g. DLC, silver on rolling elements).<br><small>Mappings: broad `pmd:PMD_0050153`</small> |
| `surface_treatment_kind` | [SurfaceTreatmentEnum](#surfacetreatmentenum) | 0..1 |  | Surface treatment applied to the part or specimen (pickling, shot peening, micro peening, laser shock peening, rolling, microtexturing, finishing to a target roughness). |
| `treatment_duration` | [Quantity](core.md#quantity) (inlined) | 0..* | `h` | Duration of blending, milling, sieving or drying, or of a surface treatment (e.g. blasting time).<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `based_on` *(narrowed)* | [SurfaceTreatmentProcedure](#surfacetreatmentprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [SurfaceTreatmentProcedure](#surfacetreatmentprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### FeedstockPreparationProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/FeedstockPreparationProcedure.md)

Plan of a feedstock preparation step — blending, milling, sieving, drying or baking — that produces a new material lot.

<small>Mappings: broad `obo:IAO_0000104`</small>

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `preparation_kind` | [PreparationKindEnum](#preparationkindenum) | 0..1 |  | Kind of preparation (blending, ball milling, sieving, drying, baking). |
| `mixing_ratio` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Share of each constituent in a blend.<br><small>Mappings: broad `pmd:PMD_0020102`</small> |
| `rotation_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `{rev}/min` | Rotation speed of a tumbler, mixer or ball mill.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `treatment_duration` | [Quantity](core.md#quantity) (inlined) | 0..* | `h` | Duration of blending, milling, sieving or drying, or of a surface treatment (e.g. blasting time).<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `treatment_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature of drying or baking.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `treatment_atmosphere` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Atmosphere of the preparation (air, argon, vacuum).<br><small>Mappings: broad `pmd:PMD_0020289`</small> |
| `retained_size_fraction` | [Quantity](core.md#quantity) (inlined) | 0..* | `um` | Size fraction kept after sieving (lower and upper bound, or mesh designation).<br><small>Mappings: broad `pmd:PMD_0050051`</small> |
| `blend_verification` | [Activity](../elements/Activity.md) (ref.) | 0..1 |  | The measurement that checked the composition of the blend (e.g. XRF).<br><small>Mappings: related `obo:OBI_0000070`</small> |
| `based_on` *(narrowed)* | [FeedstockPreparationProcedure](#feedstockpreparationprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [FeedstockPreparationProcedure](#feedstockpreparationprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### SpecimenPreparationProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/SpecimenPreparationProcedure.md)

Plan of specimen extraction, machining and metallographic preparation.

<small>Mappings: broad `obo:IAO_0000104`</small>

Has every slot of [Procedure](core.md#procedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `extraction_method` | [ExtractionMethodEnum](#extractionmethodenum) | 0..1 |  | How the specimen was cut out (wire EDM, water jet, saw, milling, turning).<br><small>Mappings: broad `pmd:PMD_0000614`</small> |
| `material_removed` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Material removed from the as-built surface by machining (or the final thickness).<br><small>Mappings: broad `pmd:PMD_0050153`</small> |
| `grinding_polishing_sequence` | `string` | 0..1 |  | Grinding and polishing steps with abrasive sizes, down to the final polish (e.g. SiC 180–2500, diamond 3/1 µm, 0.05 µm silica). |
| `mounting_method` | [MountingEnum](#mountingenum) | 0..1 |  | Embedding of the section (hot, cold, none).<br><small>Mappings: related `pmd:PMD_0020191`</small> |
| `etchant` | `string` | 0..1 |  | Etchant by composition and, where used, eponym (e.g. Kalling's No. 2, Kroll's, nital 3 %, 10 % oxalic acid electrolytic).<br><small>Mappings: broad `pmd:PMD_0020229`</small> |
| `etching_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `s` | Duration of etching.<br><small>Mappings: close `hto:HTO_0000008`</small> |
| `electrolytic_voltage` | [Quantity](core.md#quantity) (inlined) | 0..* | `V` | Voltage of electrolytic etching or electropolishing.<br><small>Mappings: broad `pmd:PMD_0000619`</small> |
| `surface_treatment_kind` | [SurfaceTreatmentEnum](#surfacetreatmentenum) | 0..1 |  | Surface treatment applied to the part or specimen (pickling, shot peening, micro peening, laser shock peening, rolling, microtexturing, finishing to a target roughness). |
| `based_on` *(narrowed)* | [SpecimenPreparationProcedure](#specimenpreparationprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [SpecimenPreparationProcedure](#specimenpreparationprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

### HeatTreatmentProcedure

is_a [Procedure](core.md#procedure) · class_uri `prov:Plan` · [schema reference](../elements/HeatTreatmentProcedure.md)

Plan of a heat treatment as an ordered list of segments, aligned with the recipes of the PMDco heat-treatment ontology (HTO).

<small>Mappings: close `pmd:PMD_0060008`</small>

Has every slot of [Procedure](core.md#procedure).

Specialised by: [DebindingSinteringProcedure](#debindingsinteringprocedure).

```mermaid
classDiagram
  direction LR
  Procedure <|-- HeatTreatmentProcedure
  HeatTreatmentProcedure *-- "*" HeatTreatmentSegment : treatment_segments
  HeatTreatmentProcedure *-- "0..1" CaseHardeningSpecification : case_hardening
```

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `treatment_designation` | [DefinedTerm](../elements/DefinedTerm.md) (inlined) | 0..1 |  | Designation of the treatment (e.g. solution treatment, H900, stress relief), with the standard that defines it.<br><small>Mappings: broad `obo:IAO_0020000`</small> |
| `treatment_segments` | [HeatTreatmentSegment](#heattreatmentsegment) (inlined) | 0..* |  | The heating, holding, cooling and quenching segments in order.<br><small>Mappings: broad `obo:BFO_0000051`</small> |
| `furnace_atmosphere` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Atmosphere in the furnace (air, argon, vacuum, nitrogen).<br><small>Mappings: broad `pmd:PMD_0020289`</small> |
| `treatment_load` | [TreatmentLoadEnum](#treatmentloadenum) | 0..1 |  | What was treated (whole part, section, individual specimens); decides which entity gets the new state. |
| `case_hardening` | [CaseHardeningSpecification](#casehardeningspecification) (inlined) | 0..1 |  | The specified outcome of a case-hardening treatment; the time-temperature schedule stays in treatment_segments. |
| `based_on` *(narrowed)* | [HeatTreatmentProcedure](#heattreatmentprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [HeatTreatmentProcedure](#heattreatmentprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

<details markdown="1">
<summary>Example: <code>HeatTreatmentProcedure-001.yaml</code></summary>

[`tests/data/valid/HeatTreatmentProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/HeatTreatmentProcedure-001.yaml)

```yaml
# Solution annealing and ageing of 17-4PH (condition H900) as an ordered list of segments.
# The order of the list is the order of the treatment.
id: ex:sop/ht-17-4ph-h900-v1
title: "17-4PH solution annealing and ageing, H900"
template_version: "1"
template_status: active
treatment_designation: {id: ex:vocab/h900, title: "H900"}
treatment_load: whole_part
furnace_atmosphere:
  - value: "argon"
treatment_segments:
  - segment_kind: heating
    target_temperature:
      - {value: 1040, unit: unit:DEG_C, has_quantity_type: quantitykind:Temperature}
  - segment_kind: holding
    target_temperature:
      - {value: 1040, unit: unit:DEG_C, has_quantity_type: quantitykind:Temperature}
    holding_time:
      - {value: 0.5, unit: unit:HR, has_quantity_type: quantitykind:Time}
  - segment_kind: quenching
    cooling_medium: air
  - segment_kind: heating
    target_temperature:
      - {value: 482, unit: unit:DEG_C, has_quantity_type: quantitykind:Temperature}
  - segment_kind: holding
    target_temperature:
      - {value: 482, unit: unit:DEG_C, has_quantity_type: quantitykind:Temperature}
    holding_time:
      - {value: 1, unit: unit:HR, has_quantity_type: quantitykind:Time}
  - segment_kind: cooling
    cooling_medium: air
```

</details>

### DebindingSinteringProcedure

is_a [HeatTreatmentProcedure](#heattreatmentprocedure) · class_uri `prov:Plan` · [schema reference](../elements/DebindingSinteringProcedure.md)

Plan of the debinding and sintering steps of sinter-based AM (metal FFF, binder jetting). The sintering profile uses treatment_segments and furnace_atmosphere of HeatTreatmentProcedure.

<small>Mappings: related `pmd:PMD_0000934`</small>

Has every slot of [HeatTreatmentProcedure](#heattreatmentprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `debinding_method` | [DebindingMethodEnum](#debindingmethodenum) | 0..1 |  | How the binder is removed (catalytic, thermal, solvent), with the agent. |
| `debinding_atmosphere` | [QualitativeAttribute](../elements/QualitativeAttribute.md) (inlined) | 0..* |  | Gas atmosphere during debinding (e.g. N₂ with acid vapour).<br><small>Mappings: broad `pmd:PMD_0020289`</small> |
| `debinding_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature of the debinding step.<br><small>Mappings: close `hto:HTO_0000006`</small> |
| `expected_shrinkage` | [Quantity](core.md#quantity) (inlined) | 0..* | `%` | Linear shrinkage expected during sintering, per direction when anisotropic (scaling applied in the design). |
| `based_on` *(narrowed)* | [DebindingSinteringProcedure](#debindingsinteringprocedure) (ref.) | 0..1 |  | The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -&gt; group variant -&gt; run). |
| `previous_version` *(narrowed)* | [DebindingSinteringProcedure](#debindingsinteringprocedure) (ref.) | 0..1 |  | The previous version of the same template (version history, not a variant). |

## Equipment, materials and parts

Records with an IRI of their own, kept in the registry and referenced from activities.

### CuttingTool

is_a [Tool](core.md#tool) · class_uri `prov:Agent` · [schema reference](../elements/CuttingTool.md)

A cutting tool in the tool list. It is a consumable (is_consumable); its use history belongs to each step or test that uses it. Referenced by cutting_tool.

<small>Mappings: close `pmd:PMD_0001998`</small>

Has every slot of [Tool](core.md#tool).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `tool_kind` | `string` | 0..1 |  | Kind and designation of the tool (end mill, ball-end mill, face mill, turning insert with ISO code, hob). |
| `tool_diameter` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Nominal diameter of the tool, with tolerance where given.<br><small>Mappings: close `pmd:PMD_0050051`</small> |
| `number_of_cutting_edges` | `integer` | 0..1 |  | Number of cutting edges (teeth, flutes). |
| `cutting_material` | `string` | 0..1 |  | Cutting material of the edges (cemented carbide, cBN, PCD, HSS, ceramic). |
| `tool_coating` | `string` | 0..1 |  | Coating of the cutting edges (e.g. multilayer TiCN, TiAlN, none).<br><small>Mappings: related `pmd:PMD_0000563`</small> |
| `measured_edge_radius` | [Quantity](core.md#quantity) (inlined) | 0..* | `um` | Cutting-edge radius measured on the tool, with the instrument.<br><small>Mappings: close `pmd:PMD_0080061`</small> |
| `tool_geometry_model` | [Document](../elements/Document.md) (inlined) | 0..1 |  | Measured or CAD model of the cutting edges (e.g. from an optical tool-measuring machine), used as simulation input. |
| `tool_state_at_start` | `string` | 0..1 |  | State of the tool at the start of a step or test (new; used, with prior cutting length or number of tests; reground). |
| `tool_exchange_rule` | `string` | 0..1 |  | Rule for changing the tool (new tool per test; after n parameter sets; at a wear limit). |
| `tool_bending_stiffness` | [Quantity](core.md#quantity) (inlined) | 0..* | `N/um` | Bending stiffness of the clamped tool, with the method (e.g. soft collision in the machine).<br><small>Mappings: close `pmd:PMD_0000949`</small> |
| `is_consumable` *(narrowed)* | `boolean` | 0..1 |  | True for tools that wear and are replaced (contact tip, nozzle, cutting insert). |

## Parts of records

Records without an IRI of their own. They are written in place, inside the record that holds them.

### GrindingWheel

class_uri `dp_mse:GrindingWheel` · [schema reference](../elements/GrindingWheel.md)

Inlined specification of a grinding wheel, as given by the wheel designation.

<small>Mappings: related `pmd:PMD_0001998`</small>

Held by: `grinding_wheel` of [GrindingProcedure](#grindingprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `abrasive_type` | `string` | 0..1 |  | Abrasive (corundum, silicon carbide, cBN, diamond). |
| `grain_size_designation` | `string` | 0..1 |  | Abrasive grain size by its designation (FEPA F80; D54, D33 for superabrasives).<br><small>Mappings: broad `pmd:PMD_0020243`</small> |
| `grain_concentration` | `string` | 0..1 |  | Concentration of superabrasive grains (e.g. C100) or structure number of a conventional wheel. |
| `wheel_bond` | `string` | 0..1 |  | Bond of the wheel (vitrified, resin, metal, hybrid). |
| `wheel_shape` | `string` | 0..1 |  | Shape code of the wheel (e.g. 1A1). |
| `wheel_dimensions` | `string` | 0..1 |  | Diameter × width × bore of the wheel (mm).<br><small>Mappings: broad `pmd:PMD_0050051`</small> |

### DressingSpecification

class_uri `dp_mse:DressingSpecification` · [schema reference](../elements/DressingSpecification.md)

Inlined record of how the wheel was trued and dressed.

Held by: `dressing` of [GrindingProcedure](#grindingprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `dressing_tool` | `string` | 0..1 |  | Truing and dressing tools (fixed single-point diamond with its carat, CVD disc, corundum block, diamond roller). |
| `dressing_depth` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Depth of cut in dressing (ae).<br><small>Mappings: broad `pmd:PMD_0001046`</small> |
| `dressing_feed_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm/min` | Feed speed of the dressing tool (vf).<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `dressing_speed` | [Quantity](core.md#quantity) (inlined) | 0..* | `m/s` | Speed of the wheel or dressing roller during dressing.<br><small>Mappings: broad `pmd:PMD_0080011`</small> |
| `dressing_interval` | `string` | 0..1 |  | When dressing is done (before each workpiece, after n passes, at a set schedule). |

### CaseHardeningSpecification

class_uri `dp_mse:CaseHardeningSpecification` · [schema reference](../elements/CaseHardeningSpecification.md)

Specification of a case-hardening treatment inlined in a HeatTreatmentProcedure; the time–temperature schedule stays in the heat-treatment segments.

<small>Mappings: related `hto:HTO_0000072`</small>

Held by: `case_hardening` of [HeatTreatmentProcedure](#heattreatmentprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `case_hardening_variant` | [CaseHardeningVariantEnum](#casehardeningvariantenum) | 0..1 |  | Variant of the treatment (gas carburising, low-pressure carburising, carbonitriding, induction hardening).<br><small>Mappings: broad `hto:HTO_0000072`</small> |
| `case_hardening_depth` | [Quantity](core.md#quantity) (inlined) | 0..* | `mm` | Depth at which the hardness falls to the threshold hardness; target (nominal, e.g. 0.8 + 0.2 mm) or measured.<br><small>Mappings: broad `pmd:PMD_0001046`</small> |
| `case_depth_threshold_hardness` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Hardness that defines the case depth (e.g. 550 HV1 in CHD550HV1), with the hardness scale.<br><small>Mappings: broad `pmd:PMD_0000773`</small> |
| `target_surface_hardness` | [Quantity](core.md#quantity) (inlined) | 0..* |  | Specified surface hardness after hardening and tempering, with scale and tolerance.<br><small>Mappings: close `mech:MECH_0002010`</small> |

### HeatTreatmentSegment

class_uri `dp_mse:HeatTreatmentSegment` · [schema reference](../elements/HeatTreatmentSegment.md)

One segment of a heat-treatment recipe.

<small>Mappings: broad `pmd:PMD_0060008`</small>

Held by: `treatment_segments` of [HeatTreatmentProcedure](#heattreatmentprocedure).

| Slot | Range | Card. | Unit | Description |
|---|---|---|---|---|
| `segment_kind` | [SegmentKindEnum](#segmentkindenum) | 0..1 |  | Kind of segment (heating, holding, cooling, quenching). |
| `target_temperature` | [Quantity](core.md#quantity) (inlined) | 0..* | `Cel` | Temperature to be reached or held in the segment.<br><small>Mappings: exact `hto:HTO_0000006`</small> |
| `temperature_change_rate` | [Quantity](core.md#quantity) (inlined) | 0..* | `K/min` | Heating or cooling rate prescribed for the segment.<br><small>Mappings: exact `hto:HTO_0000003`</small> |
| `holding_time` | [Quantity](core.md#quantity) (inlined) | 0..* | `h` | Duration of a holding segment.<br><small>Mappings: exact `hto:HTO_0000008`</small> |
| `cooling_medium` | [CoolingMediumEnum](#coolingmediumenum) | 0..1 |  | Medium of a cooling or quenching segment (water, oil, air, furnace, gas). |

Used in [`HeatTreatmentProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/HeatTreatmentProcedure-001.yaml).

## Vocabularies

Enumerations of this module. A slot with an enumeration as range accepts only these values. A term slot (range `DefinedTerm`) with *values:* recommends them but stays open: give `id` and `title` of the term. Every value of an attribute-type vocabulary has the IRI `dp_mse_vocab:<value>`; use it as `type` of a generic attribute.

### BilletPreparationEnum

How the composite billet was made.

Used by: `billet_preparation`.

| Value | Description |
|---|---|
| `cast_around_insert` | The matrix was cast around an insert. |
| `core_inserted_into_drilled_billet` | A core was inserted into a drilled billet. |
| `separate_feeding` | Matrix and reinforcement are fed separately. |

### CaseHardeningVariantEnum

Variant of the treatment.

Used by: `case_hardening_variant`.

| Value | Description |
|---|---|
| `gas_carburising` |  |
| `low_pressure_carburising` |  |
| `carbonitriding` |  |
| `induction_hardening` |  |

### CastingOrientationEnum

Axis of mould rotation.

Used by: `casting_orientation`.

| Value | Description |
|---|---|
| `horizontal` | Horizontal axis of mould rotation. |
| `vertical` | Vertical axis of mould rotation. |

### CoExtrusionVariantEnum

Variant of the process.

Used by: `coextrusion_variant`.

| Value | Description |
|---|---|
| `direct_coextrusion` | Direct co-extrusion of a composite billet. |
| `lateral_angular_coextrusion` | Lateral angular co-extrusion with fed reinforcement. |

### ConsolidationEnum

How the foamable precursor was consolidated.

Used by: `precursor_consolidation`.

| Value | Description |
|---|---|
| `cold_isostatic_pressing` |  |
| `extrusion` |  |
| `hot_pressing` |  |
| `powder_rolling` |  |

### CoolingMediumEnum

Medium of a cooling or quenching segment.

Used by: `cooling_medium`.

| Value | Description |
|---|---|
| `water` |  |
| `oil` |  |
| `air` |  |
| `furnace` | Cooling in the furnace. |
| `gas` | Gas quenching. |

### DebindingMethodEnum

How the binder is removed, with the agent.

Used by: `debinding_method`.

| Value | Description |
|---|---|
| `catalytic` |  |
| `thermal` |  |
| `solvent` |  |

### ExtractionMethodEnum

How the specimen was cut out.

Used by: `extraction_method`.

| Value | Description |
|---|---|
| `wire_edm` | Wire electrical discharge machining. |
| `water_jet` |  |
| `saw` |  |
| `milling` |  |
| `turning` |  |

### FaceSheetBondingEnum

How face sheets are joined to the foam core.

Used by: `face_sheet_bonding`.

| Value | Description |
|---|---|
| `co_extrusion` |  |
| `roll_cladding` |  |
| `adhesive` |  |
| `in_situ_foaming` |  |

### FormingKindEnum

Kind of forming step.

Used by: `forming_kind`.

| Value | Description |
|---|---|
| `die_forging` |  |
| `cross_wedge_rolling` |  |
| `extrusion` |  |
| `rolling` |  |

### GrindingKinematicsEnum

Kinematics of grinding.

Used by: `grinding_kinematics`.

| Value | Description |
|---|---|
| `pendulum_grinding` |  |
| `creep_feed_grinding` |  |
| `surface_grinding` |  |
| `cylindrical_grinding` |  |
| `plunge_grinding` | Plunge (infeed) grinding. |
| `up_grinding` |  |
| `down_grinding` |  |

### GrindingVariantEnum

Grinding variant of the final surface, with the standard that requires it.

Used by: `grinding_variant`.

| Value | Description |
|---|---|
| `plunge_grinding` | Plunge (infeed) grinding. |
| `longitudinal_grinding` |  |

### HeatingMethodEnum

How the workpiece is heated before forming.

Used by: `workpiece_heating_method`.

| Value | Description |
|---|---|
| `induction` |  |
| `furnace` |  |
| `conduction` |  |

### LayerProcessEnum

Process used for a layer.

| Value | Description |
|---|---|
| `tape_casting` |  |
| `screen_printing` |  |
| `plasma_spraying` |  |
| `eb_pvd` | Electron-beam physical vapour deposition. |

### MachiningKindEnum

Kind of machining.

Used by: `machining_kind`.

| Value | Description |
|---|---|
| `face_milling` |  |
| `slot_milling` |  |
| `side_milling` |  |
| `ball_end_milling` |  |
| `turning` |  |
| `hard_turning` |  |
| `cryogenic_turning` |  |
| `skive_hobbing` |  |
| `weld_recontouring` | Re-contouring of welds or deposits. |

### MountingEnum

Embedding of the section.

Used by: `mounting_method`.

| Value | Description |
|---|---|
| `hot` | Hot embedding. |
| `cold` | Cold embedding. |
| `none` | Not embedded. |

### PreparationKindEnum

Kind of preparation.

Used by: `preparation_kind`.

| Value | Description |
|---|---|
| `blending` |  |
| `ball_milling` |  |
| `sieving` |  |
| `drying` |  |
| `baking` |  |

### ProcessingAttributeTypeEnum

Types for the generic attributes of processing plans: porous-metal routes, layer and coating processes for graded layers, machining, grinding, heat treatment, feedstock and specimen preparation.

| Value | Description | Kind | Typical unit | Mappings |
|---|---|---|---|---|
| `space_holder_material` | Material of the space holder (e.g. PMMA, NaCl, carbamide) and how it is removed. | quantity |  |  |
| `space_holder_size_fraction` | Particle size fraction of the space holder (lower and upper bound). | quantity | µm | broad `pmd:PMD_0050051` |
| `space_holder_volume_fraction` | Volume fraction of space holder in the powder mixture. | quantity | vol% | close `pmd:PMD_0020104` |
| `compaction_pressure` | Pressure used to compact the powder or powder–holder mixture. | quantity | MPa | close `pmd:PMD_0000896` |
| `sheet_compression_ratio` | Thickness reduction applied to a porous sheet to set its porosity. | quantity | % |  |
| `cell_size_ppi` | Nominal cell size class of a purchased foam in pores per inch. | quantity | pores per inch |  |
| `coolant_type` | Cooling lubricant of a machining or grinding step (dry, emulsion, mineral oil, minimum quantity lubrication, cryogenic CO₂ or LN₂), with product name where given. | quantity |  | related `pmd:PMD_0025026` |
| `feed_speed` | Feed speed of the workpiece, table or tool (vw, vf). | quantity | mm/min | broad `pmd:PMD_0080011` |
| `layer_process_kind` | Process used for a layer (tape casting, screen printing, plasma spraying, EB-PVD). | quantity |  | broad `pmd:PMD_0000563` |
| `firing_temperature` | Co-firing or sintering temperature of a layer stack. | quantity | °C | close `hto:HTO_0000006` |
| `layer_mass_ratio` | Mass ratio of the constituents in one layer of a graded stack. | quantity | wt% | broad `pmd:PMD_0020102` |
| `ball_to_powder_ratio` | Mass ratio of milling balls to powder. | quantity |  | related `pmd:PMD_0020102` |
| `depth_of_cut` | Depth of cut of the final machining pass. | quantity | mm | broad `pmd:PMD_0001046` |
| `cutting_speed` | Cutting speed of a machining step. | quantity | m/min | broad `pmd:PMD_0080011` |
| `feed_per_tooth` | Feed per tooth of a milling step. | quantity | mm | broad `pmd:PMD_0040001` |
| `feed_per_revolution` | Feed of the tool per revolution of the workpiece or the spindle in a cutting step (turning, boring, drilling). For deep rolling, use the named setting rolling_feed. | quantity | mm | broad `pmd:PMD_0040001` |
| `width_of_cut` | Radial width of cut of a milling step. | quantity | mm | broad `pmd:PMD_0050154` |
| `milling_mode` | Up or down milling, dry or with coolant. | quantity |  |  |
| `cutting_tool` | Cutting tool (type, diameter, number of teeth, helix, rake and clearance angles, coating, measured cutting-edge radius). Details and use history in CuttingTool (machining). | quantity |  | broad `pmd:PMD_0000602` |
| `temperature_control_point` | Where the controlling or recording thermocouple sat (furnace, load). | quantity |  |  |

### SegmentKindEnum

Kind of segment.

Used by: `segment_kind`.

| Value | Description |
|---|---|
| `heating` |  |
| `holding` |  |
| `cooling` |  |
| `quenching` |  |

### SurfaceTreatmentEnum

Surface treatment applied to the part or specimen.

Used by: `surface_treatment_kind`.

| Value | Description |
|---|---|
| `pickling` |  |
| `shot_peening` |  |
| `micro_peening` |  |
| `laser_shock_peening` |  |
| `deep_rolling` | Deep (or hydrostatic) rolling. |
| `microtexturing` |  |
| `finishing_to_target_roughness` | Finishing to a target roughness (see target_roughness). |

### TreatmentLoadEnum

What was treated; decides which entity gets the new state.

Used by: `treatment_load`.

| Value | Description |
|---|---|
| `whole_part` |  |
| `section` |  |
| `individual_specimens` |  |

<!-- END GENERATED REFERENCE -->
