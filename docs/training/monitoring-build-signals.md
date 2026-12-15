---
hide:
  - toc
---

# Exercise 5: Monitoring a build

**Module:** [monitoring](../modules/monitoring.md) · **Patterns:** [1, the process step](../design-patterns.md#pattern-1-the-process-step) and [3, templates and run nodes](../design-patterns.md#pattern-3-templates-and-run-nodes)

<div class="dpmse-trainer" data-pattern="monitoring-build-signals" markdown>

**Story.** While wall 2026-001 was built (the run *Deposition of wall 2026-001* in the registry), a pyrometer on the torch recorded the surface temperature. For this run the pyrometer sampled at 100 Hz instead of the 10 Hz of its standard set-up.

**Your task.** Describe the dataset of the signals as a `ProcessMonitoringDataset`:

1. **pick** the build the dataset is about (`is_about_activity`);
2. add the recording that produced it (`was_generated_by`), a `ProcessMonitoring`: it observes the same build (`evaluated_activity`), with the pyrometer from the registry (`used_machine`);
3. pick what was measured (`investigated_property`);
4. add the pyrometer set-up as run (`uses_configuration`): `based_on` its standard set-up, with only the changed `sampling_rate`.

**How the workspace helps.**

- Both links to the build point to the same node: the second time, it is listed **on the canvas**.
- The quantity kind of `sampling_rate` (frequency) and its unit are filled in; the list only offers units that fit.
- The signals themselves are the data, not the record. The record only says what was measured, how and on what.

</div>

Compare with [`ProcessMonitoringDataset-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/ProcessMonitoringDataset-001.yaml).
