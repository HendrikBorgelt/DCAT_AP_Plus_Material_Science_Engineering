---
hide:
  - toc
---

# Exercise 7: A simulation

**Module:** [simulation](../modules/simulation.md) · **Patterns:** [3, templates and run nodes](../design-patterns.md#pattern-3-templates-and-run-nodes) and [10, metadata and data](../design-patterns.md#pattern-10-metadata-and-data)

<div class="dpmse-trainer" data-pattern="simulation-distortion" markdown>

**Story.** The build of wall 2026-002 is simulated with a thermomechanical finite-element model to predict distortion and residual stress. The registry holds the model template (*Thermomechanical FE model of WAAM walls*) with its software, heat-source model and calibration. This run uses a time step of 0.1 s instead of the template's 0.2 s.

**Your task.** Describe the dataset of the results as a `SimulationDataset`:

1. **pick** the build it is about (`is_about_activity`): the deposition of wall 2026-002;
2. add the simulation run that produced it (`was_generated_by`);
3. add the model as run (`realized_plan`): **pick** the template it is `based_on`, and state only the time step that differs;
4. pick the computed properties (`investigated_property`): distortion and residual stress.

**How the workspace helps.**

- The template already names the heat-source calibration: you see it on the template node, and do not repeat it.
- A simulation is described like a measurement: an activity, its plan as run and what it computed.

</div>

Compare with [`SimulationDataset-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/SimulationDataset-001.yaml).
