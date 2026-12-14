# Core report for rh-first-release

Made with Gleaner, step 1 (list). The carry cost of a declaration is what has to come along when it is used elsewhere. The statement set holds the declarations of the artifact that its statement needs; the proof set holds those that the declaration together with its proof needs. A declaration is standalone when its statement set is empty: it can be stated with the base library alone.

## Version

| | |
|---|---|
| Artifact | rh-first-release |
| Repository | https://github.com/Deicyde/riemann-hypothesis |
| Commit | `a172c464f` |
| Kind of version | first release |
| Toolchain | Lean v4.33.1 |
| Base library | Mathlib at `0df444a360eaa60ab8c11dca51a86af692955474` |
| Main results | `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive` |
| Licence | none |

## Declarations

| | |
|---|---|
| Declarations | 1,062,453 |
| Theorems | 825,378 |
| Definitions | 237,075, of which 2,398 are instances |
| Dependencies between them | 15,301,601 |

## What must come along

| | |
|---|---|
| Standalone theorems | 111,239 (13.5% of the theorems) |
| Theorems whose statement needs at most 3 declarations of the artifact | 38.8% |
| Theorems whose statement needs at most 10 | 56.4% |
| Standalone theorems whose proof needs nothing from the artifact | 69.5% |
| Standalone theorems whose proof needs at most 10 declarations | 96.4% |
| Theorems whose proof needs at most 10 declarations | 45.9% |
| Theorems that are not standalone and need only definitions built from the base library | 124,227 |
| Theorems whose proof cites at most 3 theorems of the artifact directly | 80.7% |
| Definitions built from the base library alone | 38,398 |
| Statement sets with more than 3,000 members, not enumerated | 6,718 |
| Proof sets with more than 3,000 members, not enumerated | 32,390 |

## Groups and concepts

Declarations with the same non-empty statement set of at most 30 members form a group: they become usable together once that set is carried over.

| | |
|---|---|
| Groups | 269,917, holding 590,270 declarations |
| Groups with at least 2 members | 90,544 |
| Groups with at least 5 members | 19,691, holding 235,207 declarations |
| Largest group | 2,306 declarations |
| Concepts: definitions that the statement of another declaration needs | 128,956 |
| Concepts needed by at least 100 declarations | 5,672 |
| Grouped declarations whose statement set holds one of the 100 most needed concepts | 188,336 (31.9%) |
| Grouped declarations whose statement set holds one of the 1,000 most needed concepts | 339,379 (57.5%) |
| Grouped declarations whose statement set holds one of the 5,000 most needed concepts | 440,403 (74.6%) |
| Grouped declarations whose statement set holds one of the 20,000 most needed concepts | 512,544 (86.8%) |

## Use by the main results

| | |
|---|---|
| Declarations the main results depend on | 805,136 (75.8%) |
| Theorems the main results do not depend on | 173,388 |
| Of these, standalone | 17,750 |

## Files

`entries.csv` has one row per declaration; `groups.csv` lists the groups with their anchors; `concepts.csv` lists the concepts, most needed first; `proof_uses.csv` gives the theorems each proof cites; `splits.csv` sorts the standalone theorems by what their proof needs and by length; `summary.json` and `coverage.json` hold the counts above in machine-readable form.
