# Notes for agents working with this repository

Gleaner is a set of Python scripts with results on one case study, the Lean 4 proof of the Riemann Hypothesis. `llms.txt` lists the files and the web addresses of the data.

## Answering questions

- A number: `python scripts/gleaner_query.py fact <words>` or read `results/facts.json`. Each fact names its source file and the script that computed it. Quote the definition with the number, because many numbers are shares of a specific set.
- A theorem: `python scripts/gleaner_query.py search "<plain words>" -k 10`. The first call builds the index in a few seconds. A card gives the Lean name, a plain-language description, a link to the source line, what must come along, whether the checks found the fact in Mathlib, and the fields whose needs it answers. When `good_match` is false, say that the catalogue probably does not hold the fact.
- A field: `python scripts/gleaner_query.py field cryptography` lists the needs of the field and the theorems that answer them. For a longer conversation, read `fields/packs/README.md` and the two files of the field.
- The Lean statement of a card: `python scripts/gleaner_query.py statement <name>`. Give the reader the statement together with the description, because the descriptions and the field tags were written by language models.
- The axioms of a Lean project: `python scripts/gleaner_axioms.py <folder>` lists each fact that the project accepts without proof, with the cards that match it. The next section says what to do with a match.
- Novelty: the catalogue does not judge whether a result is new. It records whether the checks found the fact in Mathlib.

## Replacing an axiom of a Lean project by a theorem

`examples/close-an-axiom/` is a complete example: the theorem to copy, a script that repeats the case, and its result.

1. Run `python scripts/gleaner_axioms.py <folder of the project>`. If no card fits an axiom, search again with the fact in one sentence: `python scripts/gleaner_query.py search "<sentence>"`.
2. Read the Lean statement of the card with `python scripts/gleaner_query.py statement <id>` and compare it with the axiom: the same objects, the same hypotheses, the same conclusion.
3. Get a proof. `scripts/gleaner_take.py` takes the theorem out of the source with its proof. That version of the proof has no licence, so for a public project look for the same fact in `results/grh-lean-72fead1/standalone_statements.csv`, the readable edition under the Apache License 2.0, and keep its notice.
4. Replace `axiom` by `theorem` with the same name and statement, and prove it from the theorem you took. Keep the versions of Lean and Mathlib that the project pins; a lemma of Mathlib can have another name there.
5. Build the project and run `#print axioms` on its theorems before and after. Report both.

## Running

- Core on the example: `python scripts/gleaner_core.py examples/tiny/version.json examples/tiny/declarations.csv examples/tiny/edges.csv out` (needs duckdb, numpy and scipy; `pip install -r requirements.txt` installs them). The query tool needs only the Python standard library.
- Entry files: `python scripts/make_agent_files.py` (needs pyarrow for the Parquet file; `--no-parquet` skips it). It uses no model and fails if a quoted fact is no longer in its source document.
- Checks before a release: `python scripts/check_release.py` (no model, no network).
- MCP server: `python scripts/gleaner_mcp.py` (needs the `mcp` package), over standard input and output.

## Rules for changes

- The first release and the consolidated version of the proof have no licence. Public files hold names, locations, derived fields and our own descriptions, and never the source text of those versions.
- Results are written by scripts. Change the script and run it again; do not edit a result file by hand.
