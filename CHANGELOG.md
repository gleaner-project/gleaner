# Changes

## Version 1.1.0 (in preparation)

The first version of the paper (arXiv:2612.18066v1) describes version 1.0.0, so some numbers there differ from the ones here. `results/facts.json` holds the current value of every number, and `results/riemann-hypothesis-alpoge-0ca81d6/corrections.csv` records each correction with its reason.

**Descriptions.** All 81,025 descriptions of the cards were written again. A Lean file can declare variables and assumptions once, and the lines of a later theorem do not show them; 28,288 theorems use such conditions, and many of the earlier descriptions left them out. The new descriptions were written by GPT-6.2 Sol from the statement together with these conditions and checked by Claude Haiku 5.5. On random samples of 300 cards each, judged by Claude Opus 5.5, the share of faithful descriptions rose from 61.7% to 99.3% for the cards that use such conditions and from 91.0% to 99.7% for the others (`results/runs/description_sample_check.json`).

**Answers for the fields.** Every full statement and special case was judged again by stronger models against the Lean statement with its conditions. The 930 facts now have 23 full statements in 12 fields and 90 special cases (version 1.0.0: 26 in 14 fields, and 108). Full statements were withdrawn in cryptography (I7) and high-energy theory (A1), where a special case remains, and in quantum error correction (A3), where a lemma remains.

**Search and AI agents.** Search by meaning was tested again on the new descriptions: 78% of the targets are ranked first and 95% among the first ten (version 1.0.0: 75% and 95%). A new and larger test asks AI agents for 100 theorems drawn at random (`results/agent_lookup_test/`). With the catalogue Claude Haiku 5.5 and GPT-6 Luna find 77 and 81, after about two tool calls per question; with the source and a search tool they find 78 and 32, after about seven and eight. It replaces the comparison with the source in the first version of the paper, which had 20 questions, most of them needs of the fields that the catalogue answers directly. The grading of that earlier test counted a right name as wrong when the agent gave it with its full namespace; with this corrected, the agents answer 9 and 6 of the 20 from the source (first version of the paper: 8 and 4), and 15 and 14 with the catalogue as before.

**Does a theorem fit the problem of a reader?** The theorems were written for the proof, often in another wording than a field uses. A new test (`results/usefulness_test/`) writes the 23 facts with a full statement in Lean in the wording of their field and lets two models prove them, by themselves and with the theorem of the catalogue at hand. GPT-6.2 Sol proved each fact five times under each condition: it succeeds in 91 of 115 runs (79%) by itself and in 106 (92%) with the theorem, 13 percentage points more on average over the facts (95% interval 0 to 28, sign-flip test p = 0.11), at 34% less cost. These five runs (`repeats_summary.json`) follow a first run of each model, in which GPT-6.2 Sol proved 15 and 21 of the 23 facts and Claude Haiku 5.5 proved 9 and 13. On 30 facts that have only a special case, GPT-6.2 Sol proves 18 by itself and 19 with the theorem, Claude Haiku 5.5 proves 11 and 10.

**A case: an axiom becomes a theorem.** `scripts/gleaner_axioms.py` lists the facts that a Lean project assumes with `axiom` and searches the catalogue for each; the MCP server offers it as `find_axioms`. `examples/close-an-axiom/` shows it on a machine-learning project (arXiv:2607.13612), whose only axiom, Hadamard's inequality, is replaced by a theorem. All 37 theorems of the project then rest on Lean's standard axioms alone.

**Cost.** With the stronger models, building the whole catalogue costs about 200 US dollars (version 1.0.0: about 68).

**Reviews by people of a field.** Junhao Chen reviewed optimization and Anas Bedraoui reviewed imaging and tomography. Their notes are on the pages of the two fields.

**Scripts.** `describe_with_conditions.py`, `agent_lookup_test.py`, `usefulness_test.py`, `usefulness_repeats.py`, `usefulness_lean.py` and `gleaner_axioms.py` are new. `referee.py` has the command `ask-counted`.

## Version 1.0.0 (13 December 2026)

First public release, described in the first version of the paper.
