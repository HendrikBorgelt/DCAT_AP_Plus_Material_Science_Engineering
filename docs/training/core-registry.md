---
hide:
  - toc
---

# Exercise 1: Registry records

**Module:** [core](../modules/core.md) · **Pattern:** [2, registry records and parts of records](../design-patterns.md#pattern-2-registry-records-and-parts-of-records)

<div class="dpmse-trainer" data-pattern="core-registry" markdown>

**Story.** The lab gets a second WAAM cell with its own power source, a box of contact tips for it, and a new wire lot. They go into the registry once; from then on every run and dataset only refers to them by their IRI.

**Your task.** Add to the registry

1. **WAAM cell 2** (type *WAAM cell*) and its **welding power source**, a Fronius TPS 500i, in `machines`;
2. a link from the cell to the power source: `has_part` of the cell. It is dashed, because the power source is a record of its own;
3. a **contact tip** 1.2 mm in `tools`, marked as consumable;
4. **wire lot 4712** (ER70S-6, 1.2 mm, type *wire feedstock*) in `materials`.

**How the workspace helps.**

- You never type an IRI. Each node starts as **auto**: the IRI is generated, as your software would do.
- `type` is a list of terms that are already in use for this class. Pick one; only if nothing fits, choose **＋ New term** and give it an IRI and a label.
- Choose the **form of the material** first: a wire has a diameter, a powder has particle sizes. The unit (mm) and the quantity kind (*diameter*) are filled in.

</div>

The registry these exercises build on is [`Registry-001.yaml`](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/blob/main/tests/data/valid/Registry-001.yaml). The records you add here can be picked in the next exercises.
