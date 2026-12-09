# Use cases

Three complete scenarios, each a set of validated records in `tests/data/valid/`. They go beyond the single-class examples:

- several steps in a chain;
- templates based on templates;
- more than one dataset per workpiece;
- one scenario chosen as a stress test, to show where the schema reaches its limits.

| | Scenario | What it shows |
|---|---|---|
| [UC1](#uc1) | WAAM wall → stress relief → specimens → CT, tensile and hardness tests | A process chain with state changes; a three-level SOP chain; overrides in tests; four datasets on one wall |
| [UC2](#uc2) | Finish boring of a tube on a lathe | The structure is not WAAM-specific; a tool with its own configuration; typed generic settings |
| [UC3](#uc3) | Tandem WAAM of a graded wall (two wires, two power sources) | Device composition; one material feed per wire; material per layer; a list as one setting |

All three build on [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml): the machine pool, the ER70S-6 wire lot, the substrate plate, the institute WAAM SOP and the tensile SOP. They reference those records by IRI. Values are illustrative; the WAAM settings partly follow published studies (Aldalur et al. 2020, Martina et al. 2019, Ayan & Kahraman 2022).

**Diagram legend:**

- **Shapes:** rounded boxes are activities, rectangles are things and plans, cylinders are registry records, slanted boxes are datasets.
- **Arrows:** solid arrows are slots written in the record; dotted arrows are references to the registry. `based_on` arrows point from a run node to its template.

The tables of **effective settings** were computed with the two queries of [pattern 3](../design-patterns.md#resolving-effective-settings-in-sparql), on the RDF of all use-case records together.

---

<a id="uc1"></a>
## UC1: WAAM process chain

**Story.** Group B builds wall 2026-002 with its own variant of the institute SOP: bidirectional instead of oscillating, a fixed 120 s dwell, slightly faster travel. The wall is stress-relieved at 600 °C and scanned by CT. Then three specimens are cut:

- V2: a tensile bar along the build direction, from the middle of the wall;
- H1: a tensile bar along the travel direction, from the top;
- M1: a polished cross-section.

H1 is tested at a lower crosshead speed than the SOP prescribes. M1 gets a hardness profile with a wider indent spacing.

**Files:**

- [`Registry-uc1-waam-process-chain.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc1-waam-process-chain.yaml): new machines, the group variant, three further SOPs, a new version of the power-source configuration, the workpieces, specimens and three process steps.
- Datasets:
    - [`ProcessMonitoringDataset-uc1-monitoring.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoringDataset-uc1-monitoring.yaml)
    - [`CharacterizationDataset-uc1-ct.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc1-ct.yaml)
    - [`CharacterizationDataset-uc1-tensile-H1.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc1-tensile-H1.yaml)
    - [`CharacterizationDataset-uc1-hardness-M1.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc1-hardness-M1.yaml)

### The process chain

```mermaid
flowchart TB
  wire[("Material<br/>wire lot 4711")]
  plate[("Material<br/>plate 0815")]
  build(["DEDDeposition<br/>waam-2026-002"])
  wall["Workpiece<br/>wall-2026-002<br/>as built"]
  ht(["ManufacturingProcess<br/>stress relief 600 °C"])
  wallsr["Workpiece<br/>wall-2026-002-sr<br/>stress-relieved"]
  cut(["ManufacturingProcess<br/>wire EDM cutting"])
  v2["Specimen V2<br/>along build direction, middle"]
  h1["Specimen H1<br/>along travel direction, top"]
  m1["Specimen M1<br/>cross-section, polished"]

  wire -. used_material .-> build
  plate -. used_material .-> build
  build -- generated_item --> wall
  build -- precedes --> ht
  wall -- used_workpiece --> ht
  ht -- generated_item --> wallsr
  wallsr -. derived_from .-> wall
  ht -- precedes --> cut
  wallsr -- used_workpiece --> cut
  cut -- generated_item --> v2
  cut -- generated_item --> h1
  cut -- generated_item --> m1
  v2 -. derived_from .-> wallsr
  h1 -. derived_from .-> wallsr
  m1 -. derived_from .-> wallsr
```

### The four datasets on this chain

```mermaid
flowchart LR
  ds1[/"Dataset<br/>process monitoring"/]
  ds2[/"Dataset<br/>CT volume"/]
  ds3[/"Dataset<br/>tensile test H1"/]
  ds4[/"Dataset<br/>hardness profile M1"/]
  mon(["ProcessMonitoring<br/>pyrometer + power-source log"])
  ct(["Characterization<br/>X-ray CT"])
  tt(["TensileTest"])
  hv(["Characterization<br/>Vickers HV0.5"])
  build(["DEDDeposition<br/>waam-2026-002"])
  wallsr["wall-2026-002-sr"]
  h1["Specimen H1"]
  m1["Specimen M1"]
  cut(["wire EDM cutting"])

  ds1 -- was_generated_by --> mon -- evaluated_activity --> build
  ds2 -- was_generated_by --> ct -- evaluated_entity --> wallsr
  ds3 -- was_generated_by --> tt -- evaluated_entity --> h1
  ds4 -- was_generated_by --> hv -- evaluated_entity --> m1
  ct -- precedes --> cut
```

The query [all datasets about a part](index.md#all-datasets-about-a-part) finds all four datasets from the IRI of the as-built wall.

### Templates: three levels, and overrides in the tests

```mermaid
flowchart RL
  run["WAAMProcedure (run node)<br/>waam-2026-002/procedure<br/>50 layers, CNC program"]
  grp[("WAAMProcedure<br/>Group B variant<br/>travel 0.5 m/min, bidirectional,<br/>fixed dwell 120 s")]
  sop[("WAAMProcedure<br/>institute SOP v2")]
  ps["DeviceConfiguration (run node)<br/>power source, unchanged"]
  psv2[("DeviceConfiguration<br/>power source standard v2<br/>firmware update")]
  psv1[("DeviceConfiguration<br/>power source standard v1")]
  tplan["TensileTestProcedure (run node)<br/>rate 1 mm/min"]
  tsop[("TensileTestProcedure<br/>SOP ISO 6892-1, 2 mm/min")]
  hplan["Procedure (run node)<br/>indent spacing 1.0 mm"]
  hsop[("Procedure<br/>SOP HV0.5 profile v1<br/>spacing 0.5 mm")]

  run -- based_on --> grp -- based_on --> sop
  ps -- based_on --> psv2 -- previous_version --> psv1
  tplan -- based_on --> tsop
  hplan -- based_on --> hsop
```

The run node states only what differs from the group variant:

```yaml
realized_plan:
  id: ex:run/waam-2026-002/procedure
  title: "Procedure as run for waam-2026-002"
  based_on: ex:sop/waam-er70s6-pulse-v2-groupB
  number_of_layers: 50
  toolpath_program: {id: ex:files/wall_220x6x85_bidir.mpf, title: "CNC program"}
```

**Effective settings of the build:**

| Setting | Effective value | Comes from |
|---|---|---|
| `number_of_layers` | 50 | run |
| `toolpath_program` | `wall_220x6x85_bidir.mpf` | run |
| `travel_speed` | 0.5 m/min | group variant |
| `deposition_strategy` | bidirectional | group variant |
| `interlayer_dwell_logic` | fixed_time | group variant |
| `interlayer_dwell_time` | 120 s | group variant |
| `wire_feed_speed` | 8 m/min | institute SOP |
| `interpass_temperature` | 400 °C ⚠ | institute SOP |
| `arc_process_variant` | synergic pulsed GMAW | institute SOP |
| `contact_tip_to_work_distance` | 15 mm | institute SOP |
| `shielding_gas`, `shielding_gas_flow_rate` | Ar + 20 % CO₂, 17 L/min | institute SOP |
| `programmed_layer_height` | 1.7 mm | institute SOP |

**Effective settings of the tests and the power source:**

| Run node | Setting | Effective value | Comes from |
|---|---|---|---|
| tensile test H1 | `test_rate` | 1 mm/min | run |
| | `test_rate_control` | crosshead_speed | SOP |
| | `test_temperature` | 23 °C | SOP |
| hardness profile M1 | indent spacing | 1.0 mm | run |
| | test force | 4.903 N | SOP |
| | dwell time | 10 s | SOP |
| | standard | ISO 6507-1 | SOP |
| power source | synergic line, firmware version | as in standard v2 | standard configuration v2 |

The hardness settings are generic attributes without a type, so the query matches them by title.

### What UC1 shows

- **State changes are new workpieces.** The stress-relieved wall is a new `Workpiece` that is `derived_from` the as-built one, and the specimens point to the stress-relieved state ([pattern 4](../design-patterns.md#pattern-4-process-chains-and-material-states)). The non-destructive CT does not create a new state.
- **Three template levels work.** The institute owns the SOP, the group its variant, and the run only its two deltas.
- **⚠ Removing a setting has no expression yet.** The group variant switches from a temperature-triggered dwell to a fixed dwell, but the SOP's 400 °C interpass limit is still inherited. There are two options:
    - an explicit "not applicable" marker on named slots;
    - rules that tie dependent settings together, so that changing `interlayer_dwell_logic` invalidates the inherited `interpass_temperature`. A SHACL rule could flag the combination.
- **Device history:** the run uses version 2 of the power-source configuration (after a firmware update), which records `previous_version` v1. Older runs keep pointing to v1, so their records stay correct.
- **Measurements are ordered with the steps:** the CT `precedes` the cutting step.
- **Generic procedures still work.** The stress relief, the CT and the hardness test use generic `Procedure` records with generic attributes. The processing and characterization modules now have named procedures for all three. [`HardnessTestProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/HardnessTestProcedure-001.yaml) shows version 2 of the hardness SOP as a `HardnessTestProcedure`, with `previous_version` pointing to the generic version 1. The M1 test of UC1 keeps pointing to version 1, the version it used.

---

<a id="uc2"></a>
## UC2: Finish boring on a lathe

**Story.** A 42CrMo4 tube blank is finish-bored on CNC lathe 1 with a boring bar and a CCMT insert. For this run, the bar is clamped with a longer overhang (80 instead of 64 mm), and the feed is reduced from 0.10 to 0.08 mm per revolution. A dynamometer under the tool holder records the cutting forces. Afterwards, the roughness of the bore is measured.

**Files:**

- [`Registry-uc2-lathe-boring-bar.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc2-lathe-boring-bar.yaml)
- Datasets:
    - [`ProcessMonitoringDataset-uc2-cutting-forces.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoringDataset-uc2-cutting-forces.yaml)
    - [`CharacterizationDataset-uc2-roughness.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-uc2-roughness.yaml)

```mermaid
flowchart LR
  lathe[("Machine<br/>CNC lathe 1")]
  dyn[("Machine<br/>dynamometer")]
  bar[("Tool<br/>boring bar 16 mm")]
  insert[("Tool<br/>insert CCMT 09T304<br/>consumable")]
  lot[("Material<br/>42CrMo4+QT, lot A17")]
  blank["Workpiece<br/>tube blank 17"]
  bored["Workpiece<br/>tube 17, bored"]
  boring(["ManufacturingProcess<br/>finish boring"])
  plan["MachiningProcedure (run node)<br/>feed 0.08 mm"]
  sop[("MachiningProcedure<br/>SOP finish boring 42CrMo4<br/>vc 180 m/min, f 0.10 mm, ap 0.3 mm")]
  cfg["DeviceConfiguration (run node)<br/>overhang 80 mm"]
  stdcfg[("DeviceConfiguration<br/>boring bar standard clamping<br/>overhang 64 mm")]
  forces(["ProcessMonitoring<br/>cutting forces, 10 kHz"])
  rough(["Characterization<br/>bore roughness Ra, Rz"])

  lathe -- has_part --> dyn
  insert -- part_of --> bar
  blank -. made_of .-> lot
  boring -. used_machine .-> lathe
  boring -. used_tool .-> bar
  boring -. used_tool .-> insert
  boring -- used_workpiece --> blank
  boring -- generated_item --> bored
  bored -. derived_from .-> blank
  boring -- realized_plan --> plan -- based_on --> sop
  boring -- uses_configuration --> cfg -- based_on --> stdcfg
  cfg -. configures .-> bar
  forces -- evaluated_activity --> boring
  forces -. used_machine .-> dyn
  rough -- evaluated_entity --> bored
```

The SOP is a `MachiningProcedure` with `machining_kind: turning`. Its cutting parameters are generic attributes, each typed from the processing vocabulary:

```yaml
has_quantitative_attribute:
  - {title: "cutting speed", type: {id: dp_mse_vocab:cutting_speed, title: "cutting speed"},
     value: 180, unit: unit:M-PER-MIN, has_quantity_type: quantitykind:Speed}
  - {title: "feed per revolution", type: {id: dp_mse_vocab:feed_per_revolution, title: "feed per revolution"},
     value: 0.10, unit: unit:MilliM, has_quantity_type: quantitykind:Length}
```

**Effective settings:**

| Run node | Setting | Effective value | Comes from |
|---|---|---|---|
| boring procedure | `dp_mse_vocab:feed_per_revolution` | 0.08 mm | run |
| | `dp_mse_vocab:cutting_speed` | 180 m/min | SOP |
| | `dp_mse_vocab:depth_of_cut` | 0.3 mm | SOP |
| | `dp_mse_vocab:coolant_type` | emulsion 6 % | SOP |
| boring-bar configuration | `dp_mse_vocab:tool_overhang_length` | 80 mm | run |

### What UC2 shows

- **The structure carries over unchanged.** Machine, tool, configuration, procedure, workpiece and both datasets use the same classes as WAAM. Only the terms differ (`boring`, `boring bar`, `cutting insert`).
- **Tools have configurations too.** The overhang is a set-up of the boring bar, not a process parameter. It lives in a `DeviceConfiguration` that `configures` the tool, and the standard clamping is the tool's `standard_configuration`.
- **A purchased blank has no recorded generating step.** `made_of` links it to its material lot.
- **Typed generic settings are matched by type.** Every cutting parameter and the overhang carry an attribute type, so a run could call the cutting speed "vc" or "Schnittgeschwindigkeit" and still override it. Feed per revolution and the tool overhang had no type at first: this use case found them missing, and they were added to the processing and equipment vocabularies.
- **Gap: where on a workpiece a measurement was taken.** `LocationInPart` describes positions on specimens and in parts, but a `Characterization` has no slot for its measuring position. For the roughness ("three tracks at 20 mm depth, 120° apart"), the position is free text in the dataset description.

---

<a id="uc3"></a>
## UC3: Tandem WAAM of a graded wall

**Story.** A tandem torch with a lead and a trail wire, each from its own power source, builds a graded wall: ER70S-6 and 308LSi in alternating layer blocks, after Martina et al. (2019) and Ayan & Kahraman (2022). The SOP is still a draft. For this run, the lead wire is fed faster: 10 instead of 9 m/min.

**File:** [`Registry-uc3-tandem-fgm.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-uc3-tandem-fgm.yaml).

```mermaid
flowchart LR
  cell[("Machine<br/>tandem WAAM cell")]
  psl[("Machine<br/>power source, lead")]
  pst[("Machine<br/>power source, trail")]
  robot[("Machine<br/>six-axis robot")]
  torch[("Tool<br/>tandem torch")]
  w1[("Material<br/>ER70S-6, lot 4711")]
  w2[("Material<br/>308LSi, lot 5120")]
  run(["DEDDeposition<br/>tandem-2026-003"])
  plan["WAAMProcedure (run node)<br/>robot program<br/>material feeds: lead 10, trail 9 m/min"]
  sop[("WAAMProcedure, draft<br/>SOP tandem graded wall<br/>material feeds: lead 9, trail 9 m/min<br/>layer schedule")]
  cl["DeviceConfiguration (run node)<br/>lead, unchanged"]
  ct["DeviceConfiguration (run node)<br/>trail, unchanged"]
  scl[("DeviceConfiguration<br/>lead standard: synergic line")]
  sct[("DeviceConfiguration<br/>trail standard: synergic line")]
  wall["Workpiece<br/>graded wall 2026-003"]

  cell -- has_part --> psl
  cell -- has_part --> pst
  cell -- has_part --> robot
  torch -- part_of --> cell
  run -. used_machine .-> cell
  run -. used_tool .-> torch
  run -. used_material .-> w1
  run -. used_material .-> w2
  run -- realized_plan --> plan -- based_on --> sop
  run -- uses_configuration --> cl -- based_on --> scl
  run -- uses_configuration --> ct -- based_on --> sct
  cl -. configures .-> psl
  ct -. configures .-> pst
  run -- generated_item --> wall
```

Each wire is a `MaterialFeed` of the procedure: which lot, through which power source, in which role, at which speed. The layer schedule says which wire runs in which layers:

```yaml
material_feeds:
  - fed_material: ex:material/wire-er70s6-lot-4711
    feeding_device: ex:machine/power-source-lead-01
    feed_role: lead_wire
    feed_rate:
      - {value: 9, unit: unit:M-PER-MIN, has_quantity_type: quantitykind:Speed}
  - fed_material: ex:material/wire-308lsi-lot-5120
    feeding_device: ex:machine/power-source-trail-01
    feed_role: trail_wire
    feed_rate:
      - {value: 9, unit: unit:M-PER-MIN, has_quantity_type: quantitykind:Speed}
gradient_representation: layer_block_table
layer_schedule:
  - first_layer: 1
    last_layer: 3
    material_feeds:
      - fed_material: ex:material/wire-er70s6-lot-4711
        designed_fraction:
          - {value: 100, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
  - first_layer: 4
    last_layer: 4
    material_feeds:
      - fed_material: ex:material/wire-308lsi-lot-5120
        designed_fraction:
          - {value: 100, unit: unit:PERCENT, has_quantity_type: quantitykind:MassFraction}
  # ... layers 5-9 ER70S-6, layers 10-15 308LSi
```

The run changes the speed of the lead wire. **A list is one setting**, so the run node restates both feeds, and its list replaces the list of the SOP:

```yaml
realized_plan:
  id: ex:run/tandem-2026-003/procedure
  based_on: ex:sop/waam-tandem-fgm-v1
  toolpath_program: {id: ex:files/fgm_wall_tandem.src, title: "Robot program with wire switching"}
  material_feeds:
    - fed_material: ex:material/wire-er70s6-lot-4711
      feeding_device: ex:machine/power-source-lead-01
      feed_role: lead_wire
      feed_rate:
        - {value: 10, unit: unit:M-PER-MIN, has_quantity_type: quantitykind:Speed}
    - fed_material: ex:material/wire-308lsi-lot-5120
      feeding_device: ex:machine/power-source-trail-01
      feed_role: trail_wire
      feed_rate:
        - {value: 9, unit: unit:M-PER-MIN, has_quantity_type: quantitykind:Speed}
```

**Effective settings:**

| Setting | Effective value | Comes from |
|---|---|---|
| `material_feeds` | lead wire 10 m/min, trail wire 9 m/min | run |
| `toolpath_program` | `fgm_wall_tandem.src` | run |
| `layer_schedule` | four blocks, layers 1–15 | SOP |
| `gradient_direction`, `gradient_profile`, `gradient_representation` | along_build_direction, direct_switch, layer_block_table | SOP |
| `travel_speed` | 1.2 m/min | SOP |
| `contact_tip_to_work_distance` | 20 mm | SOP |
| `torch_angle` | 84° | SOP |
| `shielding_gas`, `shielding_gas_flow_rate` | Ar + 2.5 % CO₂, 25 L/min | SOP |
| `interlayer_dwell_logic`, `interpass_temperature` | temperature_triggered, 90–100 °C | SOP |
| `deposition_strategy` | bidirectional | SOP |
| `number_of_layers` | 38 | SOP |
| power sources (generic) | synergic line | standard configurations |

### What UC3 shows

- **Device composition works.** The cell has the two power sources and the robot as parts (`has_part`), and the torch is part of the cell.
- **Each wire is a material feed.** The feed names the lot, the power source that feeds it and its role, so the two wire speeds can be told apart. The first version of this use case had to put the wire speeds on the power-source configurations, as generic attributes matched by title.
- **A list is one setting.** The list closest to the run says which feeds run, so the run lists both feeds to change one. Details that an entry leaves out come from the entry for the same material further up: the layer blocks of the SOP name only the wire, and take its power source and speed from the procedure's feeds.
- **Material per layer is a layer schedule.** Each `LayerBlock` states only what differs from the procedure, here the feed that runs. The draft SOP fixes layers 1 to 15; later layers follow the robot program.
- **Template status:** the SOP is a `draft`, so a form would not offer it to other groups yet.
- **Still generic:** the arc settings of each power source (current, voltage, arc-length correction) have no named slots on device configurations. With synergic lines they follow from the wire feed speed, so the configurations here only name the synergic line.

---

## Gaps found by the use cases

| Gap | Found in | Proposal | Status |
|---|---|---|---|
| Removing or invalidating an inherited setting | UC1 | a "not applicable" marker on named slots, or SHACL rules for dependent settings (dwell logic and interpass temperature) | open |
| Workpiece without a recorded generating step | UC2 | `made_of` → `Material` | added |
| Measuring position on a workpiece (not a specimen) | UC2 | `measurement_location` (a `LocationInPart`) on `Characterization` | open |
| Named machining settings | UC2 | `MachiningProcedure` with cutting parameters typed from [ProcessingAttributeTypeEnum](../modules/processing.md#processingattributetypeenum) | added |
| Attribute types for feed per revolution and tool overhang | UC2 | new values `feed_per_revolution` and `tool_overhang_length` in the processing and equipment vocabularies | added |
| Per-wire settings | UC3 | `MaterialFeed` (lot, feeding device, role, rate, designed share) | added |
| Material per layer in graded builds | UC3 | `layer_schedule` of `LayerBlock` entries | added |
| Overriding one entry of a list | UC3 | a list is one setting; entries of material-feed lists are matched by their material | proposed |
| Named arc settings per power source | UC3 | a power-source configuration with named arc settings | open |
| One workpiece IRI or one IRI per material state | UC1 | one IRI per state | decided |
