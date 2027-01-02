---
license: cc-by-4.0
language:
- en
pretty_name: Gleaner cards for the Lean proof of the Riemann Hypothesis (consolidated branch)
size_categories:
- 10K<n<100K
task_categories:
- text-retrieval
task_ids:
- document-retrieval
annotations_creators:
- machine-generated
source_datasets:
- original
tags:
- mathematics
- lean4
- mathlib
- formal-proof
- formal-verification
- theorem-proving
- theorem-search
- riemann-hypothesis
- number-theory
- ai-generated
- cryptography
configs:
- config_name: default
  data_files:
  - split: train
    path: cards.jsonl.gz
---

# Gleaner cards: standalone statements of the Lean proof of the Riemann Hypothesis

**Start here:** `USING.md` is the one-page guide. A person from an applied field: open `fields/README.md`, then the page of your field, and read its first paragraph. With an AI assistant: give it `fields/packs/README.md` and the two files of your field, and ask your question. In Lean: search the cards, read a statement, take a theorem out (see "Using the cards").

| You are | Your question | Start here |
|---|---|---|
| A researcher or engineer in an applied field: cryptography, control, coding theory, quantum computing and 26 more | Does the proof hold anything that my field relies on? | `fields/README.md`, then the page of your field; its first paragraph gives the answer |
| The same, working with an AI assistant | The same, with follow-up questions | `fields/packs/README.md` and the two files of your field, `<field>.needs.json` and `<field>.jsonl` |
| A person who works in Lean | Has the lemma I need already been proved, and can I take it? | search the cards (below), read the Lean statement behind the link, take the theorem out with `gleaner_take.py` |
| A person whose Lean project assumes a fact with `axiom` | Is the fact already proved? | `gleaner_axioms.py` of the Gleaner repository lists the axioms of a project and the cards that match them; [a case](https://github.com/gleaner-project/gleaner/blob/main/examples/close-an-axiom/README.md) where a machine-learning project replaced its only axiom by a theorem |
| A maintainer of Mathlib | Which facts does the proof use again and again that the checks did not find in Mathlib? | `library_gaps.md` |
| A mathematician | How does the proof reach its conclusion, and which published results does it use? | the main line and the named published results in [the tables of the first release](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-first-release-core) |
| An AI agent | Where is what, and how do I query it? | `llms.txt` and `AGENTS.md` in [the Gleaner repository](https://github.com/gleaner-project/gleaner); the search addresses below |

Addresses: the paper, [arXiv:2612.18066](https://arxiv.org/abs/2612.18066); code and the facts file of every number, [https://github.com/gleaner-project/gleaner](https://github.com/gleaner-project/gleaner); tables of the first release, [https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-first-release-core](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-first-release-core). Search the cards over the web: `https://datasets-server.huggingface.co/search?dataset=gleaner-project/riemann-hypothesis-cards&config=default&split=train&query=<words>&offset=0&length=10`.

A machine-checked proof of this size proves many other theorems on the way to its final one. This dataset lists the 81,025 theorems of the consolidated branch whose statement uses only the base library (Mathlib), so that each can be read and reused without the rest of the proof. Every theorem has a card: where it is, what it is about, a description in plain language, whether the base library already proves it, whether its own proof needs anything of the proof besides the base library, and which applied field has a need for it.

The cards were made with Gleaner, an open-source tool and release procedure that turns a large artifact written by an AI system into a searchable catalogue. The proof is its first case study.

| | |
|---|---|
| Artifact | `leanprover-community/riemann-hypothesis`, branch `alpoge`, commit `0ca81d6329f57a9987329221c974350bdc370e4d` |
| Toolchain and base library | Lean v4.37.0-rc1, Mathlib at `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` |
| Cards | 81,025, one per standalone theorem. 81,300 statements compile against the base library alone; 275 of them take a hypothesis of the proof from their section and have no card |
| Files | `cards.jsonl.gz` (15 MB) and `cards.parquet` (the same cards), `schema.json` (every field in one sentence), `version.json`, `full_run.json` (counts of the checks), `reviewed_answers.csv`, `reuse_checks.json` (sample checks of taking a theorem out), `library_gaps.md` (theorems not found in the base library, most used first), `tags/` (tables of the tags, and the full `library_gaps.csv`), `audit/` (section hypotheses), `fields/` (an index, and a page and a profile for each of 30 fields; `fields/packs/` holds a pack for each field), `main_results.json` (the five main results in plain language) |

## What a card holds

| Field | Meaning |
|---|---|
| `id` | `<artifact>:<file>:<line>` |
| `artifact`, `commit` | The version of the proof the card refers to |
| `name`, `kind` | Lean name and kind of the declaration |
| `file`, `line_start`, `link` | Location, and a link to that line of the source at the commit |
| `statement_carry` | Number of declarations of the proof that the statement depends on; 0 for every card here |
| `object_tags` | Base-library constants in the statement, without the structural ones |
| `library_area` | Areas of the base library those constants come from, two folders deep, such as `Algebra.Ring` |
| `suggested_home` | The module of the base library that defines most of those constants |
| `library_search` | A link that searches the current base library (Loogle) for the declarations that mention all the object tags: one step to see whether the base library already has a statement about the same notions |
| `gloss`, `gloss_model` | The statement in plain language, and the model that wrote it |
| `section_hypotheses` | For 751 cards: names of the hypotheses that the theorem takes from its section; the description states them |
| `library_match` | Where a deeper lookup found the fact in the base library: the base-library declaration, its relation to the statement, and how this was certified (a short proof of the statement from the base library compiles). Run with two models on the 290 cards that answer a field need in full or as a special case; 72 carry the field |
| `gloss_check` | The check of the description by a model of another vendor that saw the statement (`faithful`, `self_contained`, `problem`, `model`) |
| `overlap`, `closed_by`, `library_lemmas`, `checks_run`, `check_note` | For every card: whether a library search (`in library`) or one step of automation (`trivial`) proves the statement from the base library, with which tactic and which library theorems; `not found by checks` otherwise. `check_note` says when a check ran out of its time budget |
| `proof_standalone` | For every card but two: `true` when the theorem compiles with its own proof against the base library alone, given the namespaces and the `open` and `variable` commands of its file; `false` when the proof cites something of the proof. `scripts/gleaner_take.py` writes such a theorem out of your own copy of the proof as a Lean file that imports the base library alone |
| `proof_axioms` | For the cards with `proof_standalone` `true`: the axioms Lean reports for the theorem with its proof (`#print axioms`). An empty list means no axiom |
| `use` | For 2,155 cards: needs of an applied field that the statement answers. Each entry has the field, the identifier of the need in the field profile, the answer of each of two models (`direct`, `special_case`, `tool`), a level (1: both models, 2: one model) and a reason. `reviewed_answers.csv` holds the answers that were judged against the Lean statement; they replace the answers of the models in `tags/field_needs.csv` and on the field pages |

A field that does not apply to a card is absent from it.

## Using the cards

With the `datasets` library:

```python
from datasets import load_dataset
cards = load_dataset("gleaner-project/riemann-hypothesis-cards", split="train")
crypto = cards.filter(lambda c: c["use"] and any(u["field"] == "cryptography" and u["level"] == 1 for u in c["use"]))
```

By words, without a model or a GPU (`search_cards.py` is a single file in the Gleaner repository):

```bash
python search_cards.py cards.jsonl.gz "covolume of an ideal lattice under the canonical embedding of a number field"
```

To use a theorem in your own Lean project, take it out of your own copy of the proof; this dataset holds no source text. The card gives the file and the line, and `gleaner_take.py` (a script of the Gleaner repository) writes the theorem with its own proof into a Lean file that imports the base library alone:

```bash
python gleaner_query.py statement det_norm_le_prod_rows      # only read the Lean statement
python gleaner_take.py https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/0ca81d6329f57a9987329221c974350bdc370e4d/src \
    Lemmata/DetNormLeProdRows/DetNormLeProdRows.lean 14 --mathlib mathlib4 --out DetNormLeProdRows.lean
```

Given the address of the source, the script fetches the one file it needs; a folder with your own copy of the proof works too. `--mathlib` names a built copy of Mathlib at the commit in the table above. With it the script compiles the file, removes the commands of the source file's context that do not compile without the rest of the proof, and says whether the result compiles. It works for the cards with `proof_standalone` true. Take theorems one at a time or file by file: names repeat across files (183 cards are named `main`), so the files it writes do not form one library. The proof has no licence, so what you may do with the text you take out is for its authors to say.

For a person of an applied field, or their AI agent: `fields/packs/` holds one pack per field, with everything the screening connects to the field, the strict answers and the loose ones, and what is needed to judge each theorem yourself (the need, the answer of each model, the description and its check, the address of the Lean statement, whether the base library seems to have it, how to take it out). Start with `fields/packs/README.md` and `<field>.needs.json`. A pack is a first screening; it does not say what is new.

For maintainers of the base library: `library_gaps.md` lists the theorems that the checks did not find in the base library, ordered by how many declarations of the first release use them (67,976 after cards with the same statement are merged; 833 are used by ten or more declarations). A fact that the proof needed again and again and that the base library does not seem to have is a candidate for it. The list is of candidates: the check is a lower bound on what the base library has, so search before you port.

From an applied field: `fields/README.md` lists 30 fields, from cryptography and coding theory to quantum mechanics, optimization and economics. The page of a field lists the mathematical facts the field relies on, 930 in total, and under each the theorems that answer it. For 113 of the 930 the best answer is a theorem that states the fact, in full (23) or under extra restrictions (90); for 431 more it is a lemma towards it. Two small models judged every pair of a need and a theorem. Every full statement and special case was then judged by two stronger models of different vendors against the Lean statement and the conditions that its file declares before it, and by a third where they differed. Cryptography (36 of 69 facts) and computer algebra (16 of 30) are served best.

The lists of facts behind these pages were drafted and reviewed by language models; people of each field can review and extend them as `fields/README.md` describes.

## How far each field can be relied on

- **No Lean source text:** The consolidated branch carries no licence, so the cards hold names, locations and derived fields, and the link leads to the statement.
- **Descriptions are written by a model:** GPT-6.2 Sol wrote the description of every card from the statement and the conditions that the Lean file declares before it. A model of another vendor (Claude Haiku 5.5) checked each one, and the result is in `gloss_check`: 99.4% are faithful, and 99.1% are faithful and can be read without the proof. A small model misses errors, so a stronger one (Claude Opus 5.5) judged a random sample of 500: 497 are faithful (99.4%, 95% interval 98.3 to 99.8). On 100 descriptions that the authors had reviewed, this judge found 11 of the 16 errors they found, so the true share can be slightly lower. Read the statement behind the link before relying on a description.
- **Use tags are judgements of language models** on field profiles that were drafted and reviewed by models; the pairs that count as a full statement or a special case were judged by stronger models against the Lean statement. A tag points to a theorem worth a look. It does not say that the base library lacks the fact, and several of the facts found are standard; that is the question the `overlap` field answers.
- **The overlap check finds overlap; it cannot rule it out.** On all cards, a library search proves 4.7% of the statements from the base library and one step of automation another 4.7%. A statement marked `not found by checks` can still be a fact the base library has in another form. A deeper lookup ran twice, with two models, on the 290 cards that answered a field need in full or as a special case in version 1.0.0 (search of the base library, a model that proposes a short proof from a library declaration, the compiler as judge), and certified 72 as base-library facts; the checks on all cards had found 7 of them. Of the 23 needs with a full statement, the deeper lookup certifies for 4 that the base library already has the theorem. The result is in `library_match`. The lookup also corrects in the other direction: the relation between the covolume and the index of a sublattice, which the proof states five times, is in the base library only for the standard volume, while the proof states it for any Haar measure.
- **A proof that compiles alone:** 71.8% of the theorems (58,143) compile with their own proof against the base library alone (`proof_standalone`); nearly all the others cite another theorem or definition of the proof. A second run asked Lean for the axioms of each (`proof_axioms`): 57,867 use only the standard axioms of Lean (`propext`, `Classical.choice`, `Quot.sound`) or some of them, 276 use no axiom, none uses `sorryAx` or any other axiom. Two theorems that had passed the first run did not pass the second and are marked `false`. Checked on samples (`reuse_checks.json`): 300 such theorems, each compiled with the statements of its own file only, all compile; `gleaner_take.py` took 300 other theorems out one by one and 299 of the files it wrote compile; it took the theorems of 200 files out file by file (561 theorems) and all 200 files compile. The one file that did not compile left the Lean option `maxSynthPendingDepth` at its default of 1, while the base library and the proof are built with 3. The script now writes this option at the head of the file, and on a third sample 300 of 300 theorems taken out one by one compile and 200 of 200 files compile (586 theorems).
- **Theorems only:** Definitions, statements that depend on definitions of the proof, and groups of declarations are not in this file.

## Corrections and reviews

`fields/reviews.csv` holds signed notes on the pages of the fields, and the page of a field prints a note under the item it is about. `corrections.csv` records what was wrong in the catalogue and how it was corrected, with who reported it, the date and the reason. `tags/library_lookup.csv` has one row for each of the 290 cards on which the deeper lookup in the base library was run, with the model, the declaration it named, and whether a short proof compiled: 72 are certified, and for 50 more the model named a declaration that exists in current Mathlib without a proof that compiled, which is a pointer and not a finding. `CONTRIBUTING.md` in the Gleaner repository says how to report a correction.

## Questions and answers

**How large is the proof, and what do the cards cover?** The first release of the Lean proof of the Riemann Hypothesis has 175,187 Lean files, 1,062,453 declarations and 825,378 theorems. These cards cover the 81,025 theorems of the consolidated branch whose statement needs only Mathlib; the proofs of 58,143 of them need only Mathlib as well.

**How do I find a theorem?** Describe it in plain words, with `datasets` and `filter` as above, with `search_cards.py`, or with the search endpoint of the dataset viewer: `https://datasets-server.huggingface.co/search?dataset=gleaner-project/riemann-hypothesis-cards&config=default&split=train&query=<words>&offset=0&length=10`.

**Can a card replace an axiom in my Lean project?** Yes, when the proof holds the fact. A Lean project on world models in machine learning ([arXiv:2607.13612](https://arxiv.org/abs/2607.13612)) accepts Hadamard's inequality as an axiom. The card `posSemidef_real_det_le_prod_diag` has the same statement, and with a proof of it in place of the axiom all 37 theorems of the project rest on Lean's standard axioms alone. [The case](https://github.com/gleaner-project/gleaner/blob/main/examples/close-an-axiom/README.md) shows how, with a text that you can give to an AI agent.

**Does Mathlib already have a theorem of the proof?** The field `overlap` says whether library search or one step of automation proves the statement from Mathlib (9.4% of the cards), and `library_match` gives the 72 cards that a deeper lookup certified. Otherwise the checks did not find the fact, which is not a proof that Mathlib lacks it.

**Is a card new mathematics?** The cards do not judge novelty. The theorems that can be stated with Mathlib alone are mostly textbook facts; the new mathematics of the proof lies near the main theorem, in the main line of [the tables of the first release](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-first-release-core).

## How this dataset relates to other resources

| Resource | What it holds | Relation to these cards |
|---|---|---|
| The release of the proof ([alpo.ge](https://alpo.ge/)) and its consolidated branch | the Lean source, which the Lean checker accepts; no licence | the cards describe the consolidated branch and link every card to its source line; they hold no source text |
| Dependency graph of the first release ([winstonyin-ax/riemann-quiver-graph](https://huggingface.co/datasets/winstonyin-ax/riemann-quiver-graph), Axiomatic AI) | every declaration and dependency of the first release | input of the tables of the first release |
| Readable edition ([lsernau/grh-lean](https://github.com/lsernau/grh-lean)) | a rewrite of the argument for human readers, Apache 2.0 | a separate version; most declarations of the first release have no counterpart in it |
| Search engines for Mathlib (LeanSearch, Lean Finder, Loogle) | search over Mathlib | the same kind of search, over theorems that a machine wrote without documentation |
| Lean Pool | complete formalisations under permissive licences, kept usable as wholes | these cards work inside one artifact, item by item |

## Community

We see this catalogue as the start of a shared resource, and we hope to build it together with the people who use it. The descriptions and the answers for the fields were written by language models, and people who know a field or know Lean see what the models miss. Everyone is welcome to review the page of a field, check an answer against its Lean statement, correct a description, name the Mathlib declaration of a theorem, or propose the list of facts of a further field. A contribution is one note with three things: what it is about, what is wrong or missing, and what it should say. Send it by [opening a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) on this dataset or by [opening an issue](https://github.com/gleaner-project/gleaner/issues/new/choose) in the Gleaner repository; a maintainer adds it to the record with your name, the date and the reason. People who make a substantial contribution to further versions of the paper and to follow-up papers, such as putting the list of a field in order, building the catalogue of another proof, or improving the framework, are invited to join as co-authors; every contributor is named in the record and acknowledged. [The page of the Gleaner project](https://huggingface.co/gleaner-project) says what we hope to build together.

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

## Licence and credit

The cards (descriptions, tags and other derived fields) are licensed under CC BY 4.0. The proof they describe is the work of its authors and of the volunteers who consolidated it; names of declarations and file locations are theirs.
