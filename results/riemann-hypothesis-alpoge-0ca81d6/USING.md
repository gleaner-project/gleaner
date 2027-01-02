# How to use this catalogue

The catalogue answers one question for three kinds of reader: what does the Lean proof of the Riemann Hypothesis hold, besides its main theorem, that I can use? It is a first screening made by a compiler and by language models. It tells you what is there and what it needs. It does not tell you what is new.

## If you work in an applied field

1. Open `fields/README.md` and find your field (30 fields, from cryptography to control).
2. Open the page of your field and read the first paragraph. It says how many of the facts your field relies on have a full statement in the proof, how many a special case, and for how many no match was found. "No match found" is an answer: the screening of the cards found no theorem for that fact.
3. Read "On the route of the proof": the published results, main-line theorems and definitions of the proof that your field uses. This is where the proof does its own mathematics.
4. For any theorem that interests you, follow its link to the Lean source, or run `python scripts/gleaner_query.py statement <theorem>`.

## If you use an AI assistant

Give it three files and ask your question in your own words: `fields/packs/README.md`, `fields/packs/<field>.needs.json` and `fields/packs/<field>.jsonl` (add `<field>.route.jsonl` for the route of the proof). The README tells the assistant what every value means and who produced it. A question that works: "What does this proof hold for my field, which of it might be new, and what is not there?" Ask the assistant to read the Lean statement before it relies on a description.

## If you work in Lean

```bash
python scripts/gleaner_query.py search "determinant bounded by the product of row norms"
python scripts/gleaner_query.py statement det_norm_le_prod_rows
python scripts/gleaner_take.py <address or folder of the source> <file> <line> --mathlib <built Mathlib> --out Taken.lean
```

Search says so when nothing matches well. `statement` fetches the Lean statement to your machine. `gleaner_take.py` writes a theorem with its own proof into a file that imports Mathlib alone and says whether it compiles; it works for the 58,143 cards with `proof_standalone` true. `library_gaps.md` lists the theorems that the checks did not find in Mathlib, most used first.

Does your Lean project assume a fact with `axiom`? This command lists the axioms of a project and the cards that match each of them, and [this case](https://github.com/gleaner-project/gleaner/blob/main/examples/close-an-axiom/README.md) shows how a theorem takes the place of an axiom:

```bash
python scripts/gleaner_axioms.py <folder of your Lean project>
```

## How far to trust each thing

| What you read | Who produced it | How far to trust it |
|---|---|---|
| A theorem exists, where it is, what it needs | computed from the proof | exact |
| It can be stated with Mathlib alone; its proof compiles on Mathlib alone; its axioms | the Lean compiler | exact, for the commit of Mathlib named in `version.json` |
| "Not found in the base library" | the Lean compiler, by search | a lower bound: the fact can be in Mathlib in another form |
| The description of a theorem | GPT-6.2 Sol, checked by a model of another vendor | on a random sample of 500, a stronger model judges 99.4% faithful to the statement and its conditions; read the Lean statement before you rely on it |
| The sentence of a fact your field relies on | drafted by a model | written to search with; two stronger models found 4 in 10 imprecise or incorrect as written, and where they did the page gives a precise statement that a model proposed |
| "Full statement", "special case", "lemma only" | two small models; then every full statement and special case by stronger models of different vendors against the Lean statement and its conditions | a screening; confirmed by people of the field where a page says so |
| Links to the route of the proof | two models, from titles and descriptions that a model wrote | pointers for where to read; whether a formal statement matches the published result is for a reader of the literature to judge |

A formal theorem is exactly what its Lean statement says. A sentence in plain language about it, whether a description or a fact from a field, can say more or less than that statement. When it matters, the Lean statement decides.

## Telling us what is wrong

Corrections are welcome and are recorded with your name, the date and your reason: a description that misstates a theorem, an answer that is wrong, a fact that is missing from the list of your field or stated wrongly there. `CONTRIBUTING.md` in the Gleaner repository says how; corrections are kept in `corrections.csv` and reviews in `fields/reviews.csv`.
