# Overview

## What is dp_MSE?

dp_MSE is a **profile** of DCAT-AP+. A profile takes a general standard and narrows and extends it for one field. dp_MSE does this for materials science and engineering:

- it adds classes for manufacturing, monitoring, testing and simulation steps;
- it adds slots for the settings of those steps;
- it adds vocabularies for kinds of devices, materials, processes and measured properties.

Everything else, such as datasets, distributions, agents and licences, comes unchanged from DCAT-AP+ and DCAT-AP.

The central question of dp_MSE is: **how was this dataset created?** The answer is a small provenance graph:

- the dataset;
- the activity that generated it;
- the plan the activity followed;
- the devices and materials it used;
- the thing or step it evaluated;
- through `derived_from` and `was_generated_by`, the whole process chain behind that thing.

## Where dp_MSE sits

```mermaid
flowchart TB
  dcatap["DCAT-AP 3<br/><i>datasets for catalogues</i>"]
  plus["DCAT-AP+<br/><i>generating activity, evaluated entity,<br/>devices, plans, attributes</i>"]
  core["dp_MSE core<br/><i>process step, templates, registry,<br/>materials, workpieces, specimens, Quantity</i>"]
  dep["deposition"]
  proc["processing"]
  mon["monitoring"]
  char["characterization"]
  sim["simulation"]
  chem["chem-dcat-ap"]
  cat["CoreMeta4Cat"]
  m4i["metadata4ing<br/><i>processing-step pattern</i>"]
  pmd["PMDco, QUDT, OBO<br/><i>mappings and units</i>"]

  dcatap --> plus --> core
  core --> dep & proc & mon & char & sim
  plus --> chem --> cat
  m4i -. "pattern adopted" .-> core
  pmd -. "mappings" .-> core
```

dp_MSE stands next to [chem-dcat-ap](https://github.com/nfdi-de/chem-dcat-ap) and [CoreMeta4Cat](https://nfdi4cat.github.io/CoreMeta4Cat/). They extend DCAT-AP+ in the same way for chemistry and catalysis. The structure of this documentation follows CoreMeta4Cat.

## Three kinds of records

Every dp_MSE record is one of three kinds:

- **datasets**, what was published;
- **activities**, what happened;
- **things**, what was used, made or examined.

Plans (procedures and device configurations) describe how an activity was meant to be carried out.

```mermaid
classDiagram
  direction LR
  class ProcessMonitoringDataset
  class CharacterizationDataset
  class SimulationDataset
  class ProcessMonitoring
  class Characterization
  class Simulation
  class ManufacturingProcess
  class Procedure
  class DeviceConfiguration
  class Machine
  class Tool
  class Material
  class Workpiece
  class Specimen

  ProcessMonitoringDataset --> ProcessMonitoring : was_generated_by
  CharacterizationDataset --> Characterization : was_generated_by
  SimulationDataset --> Simulation : was_generated_by

  ProcessMonitoring --> ManufacturingProcess : evaluated_activity
  Characterization --> Specimen : evaluated_entity
  Characterization --> Workpiece : evaluated_entity
  SimulationDataset ..> ManufacturingProcess : is_about_activity

  ManufacturingProcess --> Procedure : realized_plan
  ManufacturingProcess --> DeviceConfiguration : uses_configuration
  ManufacturingProcess --> Machine : used_machine
  ManufacturingProcess --> Tool : used_tool
  ManufacturingProcess --> Material : used_material
  ManufacturingProcess --> Workpiece : used_workpiece / generated_item
  ManufacturingProcess --> ManufacturingProcess : precedes

  Specimen --> Workpiece : derived_from
  Workpiece --> Workpiece : derived_from
  Workpiece --> Material : made_of
  DeviceConfiguration --> Machine : configures
  Procedure --> Procedure : based_on
  Tool --> Machine : part_of
```

All activities share one description of a process step ([pattern 1](design-patterns.md#pattern-1-the-process-step)). So `Characterization` and `Simulation` also have `realized_plan`, `used_machine` and `uses_configuration`; the picture leaves them out to stay readable.

## What dp_MSE adds to DCAT-AP+

Every dp_MSE class narrows a DCAT-AP+ class and keeps its RDF class:

| dp_MSE | narrows (DCAT-AP+) | RDF class |
|---|---|---|
| `ManufacturingProcess` | `EvaluatedActivity` | `prov:Activity` |
| `ProcessMonitoring`, `ServiceMonitoring`, `Characterization`, `Simulation` | `DataGeneratingActivity` | `prov:Activity` |
| `Procedure` and all procedure classes, `DeviceConfiguration`, `ExperimentalDesign` | `Plan` | `prov:Plan` |
| `Machine`, `Tool`, `IntegratedSensor` | `Device` | `prov:Agent` |
| `Material` | `Entity` | `prov:Entity` |
| `Workpiece`, `Specimen` | `EvaluatedEntity` | `prov:Entity` |
| `ProcessMonitoringDataset`, `CharacterizationDataset`, `SimulationDataset` | `Dataset` | `dcat:Dataset` |
| `Quantity` | `QuantitativeAttribute` | `qudt:Quantity` |

**Activities:**

```mermaid
classDiagram
  direction LR
  class Activity {
    <<DCAT-AP+>>
  }
  class EvaluatedActivity {
    <<DCAT-AP+>>
  }
  class DataGeneratingActivity {
    <<DCAT-AP+>>
  }
  class ProcessStepMixin {
    <<mixin>>
  }

  Activity <|-- EvaluatedActivity
  Activity <|-- DataGeneratingActivity
  EvaluatedActivity <|-- ManufacturingProcess
  ManufacturingProcess <|-- DEDDeposition
  DataGeneratingActivity <|-- ProcessMonitoring
  DataGeneratingActivity <|-- ServiceMonitoring
  DataGeneratingActivity <|-- Characterization
  DataGeneratingActivity <|-- Simulation
  Characterization <|-- TensileTest
  ProcessStepMixin <|.. ManufacturingProcess
  ProcessStepMixin <|.. ProcessMonitoring
  ProcessStepMixin <|.. Characterization
  ProcessStepMixin <|.. Simulation
```

**Plans:**

```mermaid
classDiagram
  direction LR
  class Plan {
    <<DCAT-AP+>>
  }
  class TemplateMixin {
    <<mixin>>
  }

  Plan <|-- Procedure
  Plan <|-- DeviceConfiguration
  Plan <|-- ExperimentalDesign
  Procedure <|-- DEDProcedure
  Procedure <|-- PBFProcedure
  Procedure <|-- HeatTreatmentProcedure
  Procedure <|-- MachiningProcedure
  Procedure <|-- HardnessTestProcedure
  Procedure <|-- SimulationProcedure
  DeviceConfiguration <|-- SensorConfiguration
  TemplateMixin <|.. Procedure
  TemplateMixin <|.. DeviceConfiguration
```

**Devices and things:**

```mermaid
classDiagram
  direction LR
  class Device {
    <<DCAT-AP+>>
  }
  class Entity {
    <<DCAT-AP+>>
  }
  class EvaluatedEntity {
    <<DCAT-AP+>>
  }
  class EquipmentMixin {
    <<mixin>>
  }

  Device <|-- Machine
  Device <|-- Tool
  Tool <|-- CuttingTool
  EquipmentMixin <|.. Machine
  EquipmentMixin <|.. Tool
  Entity <|-- EvaluatedEntity
  Entity <|-- Material
  Material <|-- Lubricant
  EvaluatedEntity <|-- Workpiece
  EvaluatedEntity <|-- Specimen
```

The diagram of plans shows a few of the 32 procedure classes. The module pages list them all.

A **mixin** is a bundle of slots that several classes share. `ProcessStepMixin` gives every activity the process-step slots, and `TemplateMixin` gives every plan the template slots. The deposition module bundles its settings by topic in the same way: path, atmosphere, thermal management, arc, laser, electron beam, wire feed and powder feed.

## Six modules

The schema is split into six files. They import each other in one direction only:

```mermaid
flowchart BT
  core["dp_mse_core"]
  dep["dp_mse_deposition"]
  proc["dp_mse_processing"]
  mon["dp_mse_monitoring"]
  char["dp_mse_characterization"]
  sim["dp_mse_simulation"]
  top["dp_mse.yaml<br/><i>imports all modules</i>"]
  plus["DCAT-AP+ (pinned copy)"]

  core --> plus
  dep --> core
  proc --> core
  mon --> core
  char --> core
  sim --> core
  top --> dep & proc & mon & char & sim
```

| Module | Holds | Examples of classes |
|---|---|---|
| [Core](modules/core.md) | the process step, templates, registry records, values, composition, events, experimental designs | `ManufacturingProcess`, `Procedure`, `Machine`, `Material`, `Workpiece`, `Specimen`, `Quantity`, `Registry` |
| [Deposition](modules/deposition.md) | plans and runs of additive deposition, setting bundles, per-layer and per-region overrides | `DEDDeposition`, `WAAMProcedure`, `LaserDEDProcedure`, `PBFProcedure`, `LayerBlock`, `MaterialFeed` |
| [Processing](modules/processing.md) | plans of the other manufacturing steps, their tools | `HeatTreatmentProcedure`, `MachiningProcedure`, `GrindingProcedure`, `CuttingTool`, `SurfaceTreatmentProcedure` |
| [Monitoring](modules/monitoring.md) | recording signals during manufacturing or in service | `ProcessMonitoring`, `SensorConfiguration`, `MachineLog`, `StatisticalMonitoring`, `ServiceMonitoring` |
| [Characterization](modules/characterization.md) | tests and measurements, with their procedures | `Characterization`, `TensileTestProcedure`, `HardnessTestProcedure`, `DiffractionProcedure`, `ResidualStressResult` |
| [Simulation](modules/simulation.md) | simulations, model chains, calibrations | `Simulation`, `SimulationProcedure`, `ModelCalibration`, `SimulationCoupling` |

In numbers, the profile has:

- about 100 classes, most of them procedures, setting bundles and parts of records;
- about 600 slots;
- about 110 enumerations, five of them attribute-type vocabularies.

Most slots are settings that a form shows only when they apply.

A module can use everything from `core` but nothing from a sibling module. When a record points to a record of another module, its range is the common base class. For example, `blend_verification` (processing) points to an `Activity`, not to a `Characterization`.

## Registry and records

dp_MSE separates what is described **once** from what is described **per measurement**:

```mermaid
flowchart LR
  subgraph REG["Registry (described once)"]
    direction TB
    pool["Machine pool<br/>Machine"]
    tools["Tool list<br/>Tool, CuttingTool"]
    lots["Material lots<br/>Material, Lubricant"]
    sops["SOPs<br/>procedure templates"]
    stdcfg["Standard configurations<br/>DeviceConfiguration templates"]
    chain["Process chain<br/>ManufacturingProcess,<br/>Workpiece, Specimen"]
    doe["Experimental designs"]
  end
  subgraph REC["Dataset record (per measurement)"]
    direction TB
    ds["Dataset"]
    act["generating activity"]
    runplan["plan as run<br/>(differences only)"]
    runcfg["configuration as run<br/>(differences only)"]
    ds --> act
    act --> runplan
    act --> runcfg
  end
  act -. "used_machine, used_tool" .-> pool
  act -. "used_tool" .-> tools
  act -. "evaluated_entity / activity" .-> chain
  runplan -. based_on .-> sops
  runcfg -. based_on .-> stdcfg
  chain -. "used_material, made_of" .-> lots
  chain -. "part_of_design" .-> doe
```

The **registry** holds the machine pool, the tool list, the material lots, the SOPs and standard configurations, and the workpieces, specimens and steps of the process chains. Datasets reference these entries by IRI. Only the *run nodes*, the plan and the configuration as they were used, are written into the record itself.

!!! warning "One rule matters more than the others"
    Settings of a run are never written onto a shared record such as a machine. They go into the run's own configuration or plan node. Otherwise two runs would leave two different settings on one machine, and neither run could be reconstructed.

## The life of a part, in records

| What happens | Record | Module |
|---|---|---|
| Wire lot arrives | `Material` in the registry | core |
| SOP is written | `WAAMProcedure` template in the registry | deposition |
| Wall is built | `DEDDeposition` with a run node `based_on` the SOP; `Workpiece` "as built" | deposition, core |
| Temperatures are recorded during the build | `ProcessMonitoringDataset` → `ProcessMonitoring` evaluating the build | monitoring |
| Wall is stress-relieved | `ManufacturingProcess` with a `HeatTreatmentProcedure`; new `Workpiece` "stress-relieved", `derived_from` the as-built one | processing, core |
| Specimens are cut | `ManufacturingProcess` with a `SpecimenPreparationProcedure`; `Specimen` records with location and orientation | processing, core |
| Tensile test | `CharacterizationDataset` → `TensileTest` evaluating the specimen | characterization |
| Distortion is simulated | `SimulationDataset` about the build, with a `SimulationProcedure` and a referenced `ModelCalibration` | simulation |

The [use cases](working-with-data/use-cases.md) work through such chains with validated files.

## Further reading

- [Design patterns](design-patterns.md): the recurring solutions behind the model.
- [Getting started](getting-started.md): a first record, validated and converted.
- [Schema reference](elements/index.md): every element with all its properties.
