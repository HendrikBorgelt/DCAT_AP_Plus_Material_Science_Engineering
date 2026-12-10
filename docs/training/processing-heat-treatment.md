---
hide:
  - toc
---

# Exercise 4: A heat treatment

**Module:** [processing](../modules/processing.md) · **Patterns:** [4, process chains and material states](../design-patterns.md#pattern-4-process-chains-and-material-states) and [3, templates and run nodes](../design-patterns.md#pattern-3-templates-and-run-nodes)

<div class="dpmse-trainer" data-pattern="processing-heat-treatment" markdown>

**Story.** On 12 November 2026, wall 2026-001 is stress-relieved in furnace 1 before more specimens are cut. The treatment follows an SOP that already exists: the one you wrote in [exercise 3](processing-heat-treatment-sop.md), or the 600 °C SOP in the registry.

**Your task.** Describe the step as a `ManufacturingProcess` of type *stress-relief annealing*:

1. **pick** the as-built wall 2026-001 (`used_workpiece`) and the furnace (`used_machine`) from the registry;
2. add the plan as run (`realized_plan`) and **pick** the SOP it is `based_on`. Watch the canvas: the segments of the SOP come with it. You do not describe them again;
3. a **new** workpiece comes out (`generated_item`): the stress-relieved wall. It is `derived_from` the as-built wall, which you pick again.

**How the workspace helps.**

- A state change is a new workpiece with its own IRI. Measurements on the treated wall then point to the new state, not to the as-built one.
- A picked record is read-only. To describe a new one instead, open its IRI field and choose **Auto: a new record**.

</div>

Compare with [`ManufacturingProcess-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ManufacturingProcess-001.yaml).
