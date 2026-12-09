# About dp_MSE

dp_MSE extends [DCAT-AP+](https://nfdi-de.github.io/dcat-ap-plus/) for materials science and engineering. It describes the metadata of manufacturing process chains: additive manufacturing (directed energy deposition, powder bed fusion, material extrusion), the processing steps before and after it, process monitoring, characterization and simulation.

| | |
|---|---|
| Version | 0.1.0, a first draft: classes and slots may still change |
| Licence | MIT |
| Schema IRI | `https://w3id.org/HendrikBorgelt/dp_MSE` |
| Source | [github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering) |

## Where dp_MSE comes from

dp_MSE was derived from the literature, not designed top-down:

1. **A catalogue of metadata attributes.** Publications on wire arc and laser DED, powder bed fusion, heat treatment, machining, testing and simulation were read for the parameters they report. Each parameter was classified by how often it is available, how relevant it is and how certain the classification is.
2. **Term files per topic.** The catalogue entries were grouped into topics (DED procedure, equipment, material, monitoring, residual stress, tribology, …), and each entry was marked as a setting, an attribute type or a vocabulary value.
3. **A skeleton.** The recurring structures were designed first and tested on three use cases: the process step, templates and run nodes, the registry, quantities.
4. **The modules.** The terms were placed into the skeleton, module by module. Since then, the schema is maintained by hand.

dp_MSE builds on:

- [DCAT-AP+](https://nfdi-de.github.io/dcat-ap-plus/) for datasets, activities and their provenance;
- [PROV-O](https://www.w3.org/TR/prov-o/), through DCAT-AP+;
- the processing-step pattern of [metadata4ing](https://w3id.org/nfdi4ing/metadata4ing);
- [QUDT](https://qudt.org/) for units and quantity kinds;
- the [Platform MaterialDigital core ontology (PMDco)](https://w3id.org/pmd/co) and its application ontologies, as mappings.

## Traceability annotations

Most elements carry annotations that link them to the catalogue they came from:

| Annotation | Meaning |
|---|---|
| `catalogue_ids` | the entries of the literature catalogue the element was derived from, e.g. `D21, D106` |
| `term_file` | the topic file of the catalogue |
| `pmdco_proposal`, `pmdco_proposal_definition` | a label and definition proposed for PMDco, where PMDco has no term yet. The element then has a broad mapping to the closest PMDco term. |
| `mapping_note` | notes on how the parameter is represented, e.g. "constant, per layer block, or along the path" |
| `typical_unit`, `ucum_code`, `value_range`, `group` | on vocabulary values: the usual unit, the kind of value, and the class the value belongs to |

The catalogue itself is a working document of the project and is not part of this repository. The identifiers are kept so that every element can be traced back to its sources.

## Known limitations

dp_MSE is a first version. The points below are known and open. Where there is a workaround, it is given.

| Limitation | Effect | Workaround or plan |
|---|---|---|
| **An inherited setting cannot be removed.** | A run node can override a template's setting, but not say that it no longer applies. In [UC1](working-with-data/use-cases.md#uc1), the SOP's interpass limit is still inherited after the group variant switched to a fixed dwell. | Open. Candidates: a "not applicable" marker on named slots, or rules for dependent settings. |
| **No measuring position on a workpiece.** | A `Characterization` cannot say where on a workpiece it measured ([UC2](working-with-data/use-cases.md#uc2)). Specimens have their extraction location. | Write the position into the dataset description. Proposal: a `measurement_location` slot. |
| **Every quantity needs a `value`.** | DCAT-AP+ requires `value`. A range without a characteristic value (a sieve cut of 45–106 µm, a measuring range) has none. | Open. A possible convention: the characteristic value in `value`, the range in `lower_bound` and `upper_bound`, the original text in `reported_value`. |
| **Attribute types are not bound per class.** | The `type` of a generic attribute accepts any term; the schema cannot restrict it to the vocabulary of the module. | The module pages list the vocabulary that belongs to each module. Forms can offer it. |
| **Arc settings per power source** | A tandem set-up's current, voltage and arc-length correction per power source have no named slots. | Generic attributes on each power source's configuration ([UC3](working-with-data/use-cases.md#uc3)). |
| **Typical units are UCUM codes.** | Slots name their typical unit as a UCUM code (`mm/s`), while records use QUDT unit IRIs (`unit:MilliM-PER-SEC`). | Forms need a mapping table from UCUM to QUDT. |
| **Named settings are marked "recommended".** | They inherit `recommended: true` from DCAT-AP+, and LinkML cannot switch it off. The optional "recommended" check of `linkml-validate` would warn about every unused setting. | Do not use the recommended check. The reference tables leave the mark out. |
| **Classes in RDF.** | `record_type` becomes a plain value (`dp_mse:record_type "LaserDEDProcedure"`), and such entries often get no `rdf:type`. Classes that share a `class_uri` (every procedure is a `prov:Plan`) cannot be told apart by `rdf:type`. | Filter on `dp_mse:record_type` in SPARQL. Plan: own class IRIs for subclasses, or `rdf:type` from `record_type`. |
| **`linkml-convert` needs `--no-validate`.** | Its built-in validation rejects valid records, because it sees references as objects. | Validate with `linkml-validate` first ([Working with data](working-with-data/index.md#converting-to-rdf)). |
| **Own prefixes through an importing schema.** | A schema that imports dp_MSE to declare a prefix validates records, but `linkml-convert` cannot load it. | Write full IRIs ([How to extend](how-to-extend.md#declaring-your-own-prefix)). |
| **Generator warnings** | The Python generator warns about `inlined_as_list` on reference slots, which DCAT-AP+ sets by default. | None needed: validation and loading are not affected. |

## Contact and contributions

Questions, errors and proposals are welcome as [issues](https://github.com/HendrikBorgelt/DCAT_AP_Plus_Material_Science_Engineering/issues). To change the schema yourself, see [How to extend](how-to-extend.md).
