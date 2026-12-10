---
hide:
  - toc
---

# Exercise 3: A heat-treatment SOP

**Module:** [processing](../modules/processing.md) · **Pattern:** [3, templates and run nodes](../design-patterns.md#pattern-3-templates-and-run-nodes)

<div class="dpmse-trainer" data-pattern="processing-heat-treatment-sop" markdown>

**Story.** The group wants a shorter stress relief for thin walls: 650 °C for 1 h instead of 600 °C for 2 h. They write it down once, as a standard operating procedure (a template). Every heat treatment that follows it will only point to it.

**Your task.** Describe the SOP as a `HeatTreatmentProcedure`:

1. title "SOP stress relief 650 °C, 1 h"; pick the type *stress-relief annealing*;
2. it is a template: version 1, status *active*; the furnace runs under argon;
3. describe the treatment as an ordered list of `treatment_segments`:
    - **heating** to 650 °C,
    - **holding** at 650 °C for 1 h,
    - **cooling** in the furnace.

**How the workspace helps.**

- Segments have no IRI: they are parts of the SOP, written in place (solid links), in the order of the treatment.
- The quantity kinds of `target_temperature` and `holding_time` are filled in; pick the units °C and h from the lists.

</div>

In [exercise 4](processing-heat-treatment.md), you can pick this SOP: its segments come with it. Compare with [`HeatTreatmentProcedure-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/HeatTreatmentProcedure-001.yaml).
