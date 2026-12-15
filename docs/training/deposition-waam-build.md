---
hide:
  - toc
---

# Exercise 2: A WAAM build

**Module:** [deposition](../modules/deposition.md) · **Patterns:** [1, the process step](../design-patterns.md#pattern-1-the-process-step) and [3, templates and run nodes](../design-patterns.md#pattern-3-templates-and-run-nodes)

<div class="dpmse-trainer" data-pattern="deposition-waam-build" markdown>

**Story.** On 10 November 2026, wall 2026-004 is built in WAAM cell 1 from wire lot 4711 on plate 0815. The group follows the institute SOP for ER70S-6 (synergic pulse, version 2), but builds 44 layers instead of 40. The power source runs with its standard configuration.

**Your task.** Describe the build as a `DEDDeposition`:

1. **pick** what already exists: the machine (`used_machine`), the wire lot and the plate (`used_material`);
2. add the plan as run (`realized_plan`), a `DEDProcedure` of the type `WAAMProcedure`: it is `based_on` the SOP, which you **pick**, and states **only what differs**: the number of layers;
3. add the power-source set-up as run (`uses_configuration`), `based_on` the standard configuration;
4. describe the new wall (`generated_item`): it did not exist before, so it is a new record.

**How the workspace helps.**

- Click a dashed link row such as `used_machine`: the box lists the records **in the registry** (and the ones from your earlier exercises). Picking one puts it on the canvas read-only: its values are known already.
- `DEDProcedure` comes in three types. Choose one at the top of the node, and the fields follow: WAAM adds the arc, laser DED the laser, electron beam DED the beam.
- Look at the **Record** tab: picked records appear as IRIs only, and the plan as run gets `record_type: WAAMProcedure`, because `realized_plan` is typed with the parent class `DEDProcedure`.

</div>

Compare with [`DEDDeposition-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/DEDDeposition-001.yaml).
