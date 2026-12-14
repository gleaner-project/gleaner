# Readable edition of the Riemann Hypothesis proof: listing and carry cost

Step 1 (list) and the standalone check of step 2 (check) of Gleaner on the readable edition of the case study.

## Versions

| | Version |
|---|---|
| Artifact | [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean), commit `72fead102f663d5c7a407964a13dc0cf9d977207` (25 November 2026), folder `grh/src` |
| Public library | Mathlib, commit `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| Lean | v4.35.0 |
| License of the artifact | Apache License 2.0 |

The artifact has two top-level source folders: `New` (306 files, the steps of the argument) and `Lib` (495 files, formalizations of known results).

## Method

1. `enumerate_declarations.py` lists every theorem and lemma with its location, docstring and statement.
2. `compile_check_statements.py` writes a skeleton for each source file (context commands and statements, proofs replaced by `sorry`, no project definitions, `import Mathlib` only) and has Lean elaborate the skeletons in 21 batches. The artifact itself is not built.
3. `build_catalogue.py` joins the two outputs.

A statement is standalone when it meets the definition in [docs/spec.md](../../docs/spec.md).

## Results

| | `New` | `Lib` | Total |
|---|---|---|---|
| Theorems and lemmas | 7,149 | 11,073 | 18,222 |
| With a docstring | 6,577 | 9,675 | 16,252 |
| Standalone (carry cost 0) | 296 | 1,010 | 1,306 |
| Standalone, documented and not private | 273 | 886 | 1,159 |
| Files that contain a standalone statement | 120 | 283 | 403 |
| Not standalone | 6,817 | 10,000 | 16,817 |
| Unchecked | 36 | 63 | 99 |

Of the 16,817 statements that are not standalone, 14,086 fail with "Unknown identifier", 1,412 with another Lean error, and 1,319 use a section variable tied to a project definition; the rule on section variables is in the specification, and it can exclude a statement whose only tie to the project is such a variable. Of the 99 unchecked statements, 98 are written without a top-level `:=` and 1 received no verdict from Lean.

### Compiler against text

A text-based pre-check flags a statement when none of its identifiers is a name that the project defines.

| | Standalone by the compiler | Not standalone or unchecked |
|---|---|---|
| Flagged by the text pre-check (907) | 778 | 129 |
| Not flagged | 528 | |

- The compiler confirms 86% of the flagged statements. Most of the others use notation that hides a project definition.
- The text pre-check finds 60% of the standalone statements. It misses statements because project definitions share short names with Mathlib (`card`, `map`, `det`, `charpoly`). Examples it missed: the index of a product of subgroups is the product of the indices; a matrix and its conjugate transpose have the same rank; over an algebraically closed field, a proper ideal of a finitely generated algebra lies in the kernel of a homomorphism to the base field.

### Run time

About 45 core-minutes for the 21 batches, about 25 minutes on a 2-core machine. Loading Mathlib takes about half a minute per batch. For comparison, building the artifact on the same machine progressed at 16 modules in 7 minutes, with about 800 modules to build.

### Overlap with Mathlib, on a sample

A spot check on 18 general-purpose standalone statements, by searching the Mathlib sources and with Loogle: 3 are in Mathlib in the same or a more general form, 6 have a close variant, and 9 were not found.

## Files

| File | Content |
|---|---|
| `catalogue.csv` | One row per theorem or lemma (18,222 rows): location, `private`, `has_docstring`, `standalone` (yes, no, unchecked), the first reason for `no`, and the text pre-check. No source text |
| `standalone_statements.csv` | The 1,306 standalone statements with docstring and statement text. Whitespace is collapsed to single spaces |
| `LICENSE-grh-lean`, `NOTICE-grh-lean` | License and notice of the artifact, which apply to the text in `standalone_statements.csv` |

## Reproducing

See the commands in the [top-level README](../../README.md#reproduce-the-results-of-the-case).
