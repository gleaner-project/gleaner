# Core report for agent-orchestrator-3028cff

Made with Gleaner, step 1 (list). The carry cost of a declaration is what has to come along when it is used elsewhere. The statement set holds the declarations of the artifact that its statement needs; the proof set holds those that the declaration together with its proof needs. A declaration is standalone when its statement set is empty: it can be stated with the base library alone.

## Version

| | |
|---|---|
| Artifact | agent-orchestrator-3028cff |
| Repository | https://github.com/ComposioHQ/agent-orchestrator |
| Commit | `3028cff4ab807c22bc24540285e131b737130787` |
| Kind of version | state of the main branch on 25 February 2026 |
| Toolchain | TypeScript 5.9.3 (compiler API) |
| Base library | TypeScript standard library and third-party packages at `not pinned` |
| Main results | none named |
| Licence | MIT |
| Kinds counted as theorems below (a statement, and a body that is told apart from it) | function |

## Declarations

| | |
|---|---|
| Declarations | 536 |
| Theorems | 300 |
| Definitions | 236, of which 0 are instances |
| Dependencies between them | 1,242 |

## What must come along

| | |
|---|---|
| Standalone theorems | 155 (51.7% of the theorems) |
| Theorems whose statement needs at most 3 declarations of the artifact | 69.0% |
| Theorems whose statement needs at most 10 | 84.7% |
| Standalone theorems whose proof needs nothing from the artifact | 39.4% |
| Standalone theorems whose proof needs at most 10 declarations | 81.9% |
| Theorems whose proof needs at most 10 declarations | 69.7% |
| Theorems that are not standalone and need only definitions built from the base library | 49 |
| Theorems whose proof cites at most 3 theorems of the artifact directly | 89.7% |
| Definitions built from the base library alone | 155 |
| Statement sets with more than 3,000 members, not enumerated | 0 |
| Proof sets with more than 3,000 members, not enumerated | 0 |

## Groups and concepts

Declarations with the same non-empty statement set of at most 30 members form a group: they become usable together once that set is carried over.

| | |
|---|---|
| Groups | 122, holding 224 declarations |
| Groups with at least 2 members | 40 |
| Groups with at least 5 members | 6, holding 54 declarations |
| Largest group | 12 declarations |
| Concepts: definitions that the statement of another declaration needs | 117 |
| Concepts needed by at least 100 declarations | 0 |
| Grouped declarations whose statement set holds one of the 100 most needed concepts | 220 (98.2%) |
| Grouped declarations whose statement set holds one of the 1,000 most needed concepts | 224 (100.0%) |
| Grouped declarations whose statement set holds one of the 5,000 most needed concepts | 224 (100.0%) |
| Grouped declarations whose statement set holds one of the 20,000 most needed concepts | 224 (100.0%) |

## Files

`entries.csv` has one row per declaration; `groups.csv` lists the groups with their anchors; `concepts.csv` lists the concepts, most needed first; `proof_uses.csv` gives the theorems each proof cites; `splits.csv` sorts the standalone theorems by what their proof needs and by length; `summary.json` and `coverage.json` hold the counts above in machine-readable form.
