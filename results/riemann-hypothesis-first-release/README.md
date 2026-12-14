---
license: cc-by-4.0
language:
- en
pretty_name: Gleaner core tables for the first release of the Lean proof of the Riemann Hypothesis
size_categories:
- 1M<n<10M
task_categories:
- graph-ml
annotations_creators:
- machine-generated
source_datasets:
- original
tags:
- mathematics
- lean4
- mathlib
- formal-proof
- theorem-proving
- dependency-graph
- riemann-hypothesis
- ai-generated
dataset_info:
- config_name: entries
  features:
  - name: name
    dtype: string
  - name: kind
    dtype: string
  - name: module
    dtype: string
  - name: start_line
    dtype: int64
  - name: end_line
    dtype: int64
  - name: is_instance
    dtype: int64
  - name: used_by
    dtype: int64
  - name: used_by_main
    dtype: int64
  - name: statement_carry
    dtype: string
  - name: proof_carry
    dtype: string
  - name: proof_carry_lines
    dtype: int64
  - name: proof_carry_files
    dtype: int64
  - name: group
    dtype: string
  - name: proof_uses
    dtype: int64
  - name: base_definitions_only
    dtype: int64
- config_name: groups
  features:
  - name: group
    dtype: string
  - name: members
    dtype: int64
  - name: anchors
    dtype: string
  - name: anchor_kinds
    dtype: string
  - name: anchor_lines
    dtype: string
configs:
- config_name: entries
  data_files: entries.csv.gz
- config_name: groups
  data_files: groups.csv.gz
- config_name: concepts
  data_files: concepts.csv.gz
- config_name: splits
  data_files: splits.csv.gz
---

# Gleaner core tables: first release of the Lean proof of the Riemann Hypothesis

One row for each of the 1,062,453 declarations of the first release, with what the declaration has to carry along to be reused elsewhere. The tables are the output of the first step of Gleaner, which needs no language model, on the dependency graph of this release that Winston Yin of Axiomatic AI published ([winstonyin-ax/riemann-quiver-graph](https://huggingface.co/datasets/winstonyin-ax/riemann-quiver-graph)). [report.md](report.md) has the counts.

| You are | Your question | Start here |
|---|---|---|
| A mathematician | How does the proof reach its conclusion? | `main_line.md`: every theorem that the main theorem depends on, level by level, with descriptions of levels 0 to 6 |
| The same | Which published results does it use? | `published/statements.md`: 460 named propositions, most of them results from the literature |
| The same | Which notions does it build on? | `concepts_top1000.md`: the 1,000 most needed concepts with descriptions |
| A researcher of an applied field | Which results on the route of the proof concern my field? | `published/field_links.csv` |
| A builder of provers or of AI research systems | Which theorems can serve as test items? | `splits.csv.gz`: standalone theorems by the size of what their proof needs |
| Anyone who wants single theorems with descriptions and checks | Which theorems can I take out and use? | [the cards of the consolidated version](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards) |
| An AI agent | Where is what? | `llms.txt` and `results/facts.json` in [the Gleaner repository](https://github.com/gleaner-project/gleaner) |

| File | Content |
|---|---|
| `version.json` | The version of the proof, the base library, the main results, and the published data that was used |
| `entries.csv.gz` (27 MB) | One row per declaration |
| `groups.csv.gz` (10 MB) | One row per group: declarations that share the same non-empty statement set of at most 30 members |
| `concepts.csv.gz` (3 MB) | One row per concept: a definition that the statement of another declaration needs, with the number of declarations that need it |
| `concept_cards.jsonl.gz`, `concepts.md`, `concepts_top1000.md` | The 20,000 most needed concepts with a description in plain language and a check of that description by a model of another vendor (`gloss_check`); the first 300 and the first 1,000 as pages. 75.8% of the descriptions were found faithful, 45.0% faithful and readable without the proof |
| `main_line.json`, `main_line.md`, `main_line_descriptions.json` | The main line of the proof: what the main theorem cites, level by level, with descriptions of the first levels |
| `published/` | The propositions to which the proof gives a name, most of them results from the literature, with descriptions and areas |
| `published/field_links.csv` | Which applied fields use these propositions, the theorems on the first levels of the main line and the 100 most needed concepts of the proof: 260 links over 20 fields that two models both named, each with the status of the result in the proof (proved, derived from hypotheses, or stated only). A screening by models from titles and descriptions; `field_links_summary.json` has the counts and `field_links_answers*.jsonl` the answer of each model |
| `proof_uses.csv.gz` (16 MB) | For every theorem whose proof cites theorems of the proof directly: their names |
| `splits.csv.gz` | The 111,239 standalone theorems by size of the proof set and by own length, for people who test provers |
| `summary.json`, `coverage.json`, `report.md` | The counts, what each step processed, and the same as a page |
| `source_counts.json` | Lean files, lines and comments of the source of the first release (it holds no comment of any kind) |
| `reprove_classes.json` | Classes of theorems by what proving them again would take, with the lines to rewrite |

Columns of `entries.csv.gz`:

| Column | Meaning |
|---|---|
| `name`, `kind`, `module`, `start_line`, `end_line` | The declaration and where it is |
| `is_instance` | 1 for an instance |
| `used_by` | Number of declarations of the proof that refer to it |
| `used_by_main` | 1 when one of the five main results depends on it |
| `statement_carry` | Size of the statement set: the declarations of the proof that the statement needs. 0 means standalone: the statement can be written with the base library alone |
| `proof_carry` | Size of the proof set: the declarations that the declaration together with its proof needs |
| `proof_carry_lines`, `proof_carry_files` | Source lines and files of the proof set |
| `group` | Identifier of the group, when the declaration is in one |
| `proof_uses` | For a theorem: the number of theorems of the proof that its proof cites directly |
| `base_definitions_only` | 1 when the statement needs only definitions that are built from the base library. 124,227 theorems are of this kind |

A set with more than 3,000 members is not enumerated and its size is written as `>3000`.

Columns of `groups.csv.gz`: `group`, `members` (number of declarations in the group), `anchors` (the declarations that have to be carried over for the group to become usable), `anchor_kinds`, `anchor_lines`.

The first release carries no licence, so the tables hold names, locations and derived numbers, and no source text. The derived fields are licensed under CC BY 4.0. To make the tables again, see the command in the README of [the Gleaner repository](https://github.com/gleaner-project/gleaner); `entries.csv` comes out identical byte for byte.

## Community

We see this catalogue as the start of a shared resource, and we hope to build it together with the people who use it. The descriptions and the answers for the fields were written by language models, and people who know a field or know Lean see what the models miss. Everyone is welcome to review the page of a field, check an answer against its Lean statement, correct a description, name the Mathlib declaration of a theorem, or propose the list of facts of a further field. A contribution is one note with three things: what it is about, what is wrong or missing, and what it should say. Send it by [opening a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-first-release-core/discussions/new) on this dataset or by [opening an issue](https://github.com/gleaner-project/gleaner/issues/new/choose) in the Gleaner repository; a maintainer adds it to the record with your name, the date and the reason. People who make a substantial contribution to further versions of the paper and to follow-up papers, such as putting the list of a field in order, building the catalogue of another proof, or improving the framework, are invited to join as co-authors; every contributor is named in the record and acknowledged. [The page of the Gleaner project](https://huggingface.co/gleaner-project) says what we hope to build together.

## Citation

Please cite the paper: Keyao Shen, Junzhe Shi and Yuan Gan, Gleaner: A Searchable Catalogue of What a Large AI-Written Proof Leaves Behind, [arXiv:2612.18066](https://arxiv.org/abs/2612.18066).

```bibtex
@misc{shen2026gleaner,
  title         = {Gleaner: A Searchable Catalogue of What a Large AI-Written Proof Leaves Behind},
  author        = {Shen, Keyao and Shi, Junzhe and Gan, Yuan},
  year          = {2026},
  eprint        = {2612.18066},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI},
  url           = {https://arxiv.org/abs/2612.18066}
}
```
