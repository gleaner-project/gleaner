# Contributing to Gleaner

Gleaner is a first screening made by a compiler and by language models. Corrections from people who know a field or know Lean are the most useful contribution, and they are recorded with the name of the person, the date and the reason.

## The short way

A note needs three things: what it is about (a fact of a field such as `control R5`, the name of a theorem, or a card), what is wrong or missing, and what it should say. Send it in one of two ways, whichever is easier for you:

- [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) on the dataset on Hugging Face and write the note there;
- [open an issue](https://github.com/gleaner-project/gleaner/issues/new/choose) in this repository and pick the form that fits: a note on the page of a field, a correction, or a request.

An example of a complete note: "control R5. Imprecise: the sentence does not separate the cases of Floquet multipliers inside, outside and on the unit circle."

A maintainer adds the note to the record with your name, or without a name if you prefer, and the page of the field then prints it under the fact. The rest of this file gives the formats of the record for those who want to send a pull request or review a whole sample.

## Reporting something that is wrong

Open an issue with the template "Correction", or send a pull request that adds one row to the corrections file of the catalogue, `results/<catalogue>/corrections.csv`. One row per correction:

| Column | What to write |
|---|---|
| `date` | the day of the report, as YYYY-MM-DD |
| `reported_by` | your name as you want it shown, or `anonymous` |
| `unit` | what the correction is about: a card id, the name of a theorem, a field and need such as `control C4`, or a file of this repository |
| `kind` | one of `description`, `answer for a need`, `need of a field`, `link to the route of the proof`, `base library`, `number`, `other` |
| `what_was_wrong` | what the catalogue says now |
| `correction` | what it should say |
| `reason` | why: a counterexample, the Lean statement, a reference, a declaration of Mathlib with its commit |
| `status` | leave empty; a maintainer writes `applied`, `recorded` or `declined` with a reason |
| `applied_in` | leave empty; the maintainer names the commit |

A correction never deletes what was there. The earlier value stays in the history of the file, and the page of the field shows the correction next to the item with your name.

What helps most:

- **A fact of your field that is stated wrongly or is missing:** The lists of facts were drafted by a model so that a search has something to look for. Two stronger models found about four in ten imprecise or incorrect as written. If you know the precise statement, write it.
- **An answer that is wrong:** A theorem listed as a full statement that is only a special case, or the other way round. The Lean statement decides.
- **A theorem that Mathlib already has:** Name the declaration and the commit of Mathlib. The checks of the catalogue give a lower bound on the overlap with Mathlib and cannot see a fact that is stated in another form.
- **A description that misstates a theorem:** Quote the Lean statement and say what the description gets wrong.

## Reviewing a sample

A reviewer who wants to do more than report single items can review a sample. The formats, and what a reviewer is asked to judge, are in [docs/review.md](docs/review.md). Reviews are published in `results/<catalogue>/fields/reviews.csv` with the reviewer's name only after the reviewer has agreed to be named.

## Source text of the proof

The first release and the consolidated branch of the proof carry no licence. Do not add text copied from their Lean source to this repository: no statements, no proofs, no docstrings. Names of declarations, file locations, numbers computed from the source and your own descriptions are fine. The readable edition (`lsernau/grh-lean`, Apache License 2.0) may be quoted with its notice.

## Code

The scripts need Python 3.9 or later. Each script states at its top what it reads and what it writes. Keep one name for one concept, as in `docs/spec.md`. A change that alters a number of the case study should also update `results/facts.json` by running `scripts/make_agent_files.py`, which checks that every quoted number is still found in its source.

Keys for model providers, Modal and Hugging Face belong in `config.env`, which is ignored by git. Never commit a key.

## Licence of contributions

Code is contributed under the Apache License, Version 2.0, and data under CC BY 4.0, the licences of this repository.
