---
hide:
  - toc
---

# Exercise 6: A tensile test

**Module:** [characterization](../modules/characterization.md) · **Patterns:** [3, templates and run nodes](../design-patterns.md#pattern-3-templates-and-run-nodes), [8, subclasses in lists](../design-patterns.md#pattern-8-subclasses-in-lists) and [10, metadata and data](../design-patterns.md#pattern-10-metadata-and-data)

<div class="dpmse-trainer" data-pattern="characterization-tensile-test" markdown>

**Story.** Specimen V1 was cut from wall 2026-001 along the build direction; it is in the registry. On 9 November 2026 it is tested in tension on the universal testing machine, following the tensile SOP of the registry without changes.

**Your task.** Describe the dataset of the test as a `CharacterizationDataset`:

1. **pick** the specimen the dataset is about (`is_about_entity`);
2. add the test that produced it (`was_generated_by`), a `TensileTest` that examines the same specimen (`evaluated_entity`);
3. add its plan as run (`realized_plan`): the SOP is used unchanged, so the plan only points to it (`based_on`);
4. pick the testing machine and the properties that were determined (`investigated_property`).

**How the workspace helps.**

- `was_generated_by` is typed with the parent class `Characterization`. In the **Record** tab, the test gets `record_type: TensileTest`, so a program reading the list knows the subclass.
- The stress-strain curve is the data. The record only names the properties.

</div>

Compare with [`CharacterizationDataset-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/CharacterizationDataset-001.yaml).
