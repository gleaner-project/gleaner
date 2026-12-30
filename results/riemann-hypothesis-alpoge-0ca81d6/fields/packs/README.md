# Field packs: everything the screening connects to a field

One file per field, for a person of the field or their AI agent. A pack is a first screening, and it leaves the
judgement to you: it does not say whether a theorem is new or matters. It returns every theorem of the catalogue that
at least one of two judging models connected to a mathematical fact the field relies on (a need), the strict answers
and the loose ones, together with what you need to judge it yourself.

A pack covers what the screening reached. The needs were drafted and reviewed by models, and a theorem relevant to a
fact that is not on the list is not in the pack. The whole catalogue
(81,025 theorems) stays searchable: `scripts/gleaner_query.py search "<words>"`, or the MCP server `scripts/gleaner_mcp.py`
for an agent, which can run its own queries with its own knowledge of the field.

## Start with two small files

`<field>.needs.json` is the overview of a field: the main results of the artifact in plain language, and every need
with its best answer and the number of theorems. It gives the counts two ways: with both judging models agreeing
(or a reading of the Lean statement), which is the count to quote, and with one model being enough. Read it first. `<field>.jsonl` holds the records.

## Two screenings

A pack holds the results of two screenings, and they answer different questions.

From the field to the proof (`<field>.jsonl`): for each fact the field relies on, is there a theorem that states it and
that can be stated with the base library alone? These theorems can be read and taken out on their own. Most are textbook facts.

From the proof to the field (`<field>.route.jsonl`): which of the published results that the proof relies on does the
field use? The proof states 460 such results as named propositions, and they are where the proof does its own
mathematics. Stating is not proving: for 190 of the 460 the proof holds a theorem with exactly that statement, for 207
a theorem that derives the result from hypotheses, and 63 are only stated; `status` says which. Each record gives the title and description
(written by a model), `status` (`proved in the proof`, `derived from hypotheses, not proved outright` or `stated only`), `use` (`result`: the field uses the result itself; `theory`: the field works with the objects it
is about), how each model says the field uses it, whether the proof holds a theorem with this statement, whether a main
result uses it, how many definitions of the proof its statement needs, and the link. Two models answered; `named_by`
says whether both named the field. These statements carry definitions of the proof, so they cannot be taken out alone;
the record tells you where to start reading. Whether the formal statement matches the published result is for a reader
of the literature to judge.

## The main results of the artifact

- `riemannHypothesis`: The Riemann hypothesis, in the formulation of the base library (Mathlib's `RiemannHypothesis`): every zero of the Riemann zeta function other than the trivial zeros has real part 1/2.
- `riemannZeta_eq_zero_re`: The same fact written out: if zeta(s) = 0, s is not one of -2, -4, -6, ... and s is not 1, then the real part of s is 1/2.
- `LFunction_ne_zero_of_half_lt_re`: For every Dirichlet character chi modulo N, the Dirichlet L-function L(chi, s) has no zero with real part greater than 1/2 (for the trivial character the point s = 1 is excluded).
- `LFunction_eq_zero_re`: The generalised Riemann hypothesis for Dirichlet L-functions: for every Dirichlet character chi, every zero of L(chi, s) with real part strictly between 0 and 1 has real part 1/2.
- `LFunction_eq_zero_re_of_isPrimitive`: The same statement for primitive Dirichlet characters.

These theorems pass the Lean checker. This catalogue does not judge the standing of the proof among mathematicians. Consequences of these results for applied fields (for example bounds that the literature states "under GRH") are not proved in the artifact unless a record says so. Written by: Claude, a language model, from the Lean statements in src/Challenge.lean and src/Main.lean of the commit.

A need with `need_assumes_riemann_hypothesis` true is a fact that the literature of the field states under the Riemann
hypothesis or its generalisation. Its hypothesis is among the main results above. The consequence itself is proved in
the artifact only if a record of that need has the relation `full statement`.

## One record

Each line of `<field>.jsonl` is one pair of a need and a theorem. A need with no theorem has one line with `theorem` null.

| Key | Meaning | Who gives it |
|---|---|---|
| `need`, `need_area`, `need_text` | the fact the field relies on, in the words of the field | drafted by a model, reviewed by a second |
| `need_assumes_riemann_hypothesis` | the text of the need assumes the Riemann hypothesis or its generalisation; see the section above | a pattern on the text |
| `answer_for_the_need` | best answer over all theorems: full statement, special case, lemma only, no match found | two models; a full statement was read against the Lean statement |
| `need_precise_statement`, and `check_of_the_sentence` in `<field>.needs.json` | two stronger models checked whether the sentence of the need is a correct and complete theorem as written; where both found a problem, the precise statement that one of them proposed. A sentence written to search with can leave out a hypothesis; a theorem was compared with the precise statement where there is one | Claude Opus 5.5 and GPT-6.2 Sol |
| `relation`, `relation_judged_by`, `relation_of_each_model`, `reason` | how this theorem relates to the need, and who said so. With `both models` it is the weaker of the two answers; with `one model of two` only one model saw a relation, and the record is kept so that nothing the screening touched is withheld | two small models; `stronger models, against the Lean statement and its conditions` for every full statement and special case: two stronger models of different vendors judged the pair with the Lean statement and the conditions that its file declares earlier in front of them, and a third where they differed; `a stronger model, against the Lean statement` where one stronger model turned down a pair that only one small model had accepted, or whose need was restated; `read against the Lean statement` for a review of a sample or an earlier reading. `reason` is the reason of the judgement that counts |
| `description`, `description_faithful`, `description_readable_without_the_proof` | what the theorem says in plain language, and the check of that description | a model (GPT-6.2 Sol), which saw the statement with the conditions that the file declares before it; a model of another vendor (Claude Haiku 5.5) |
| `link`, `raw_file`, `line` | the source line on GitHub, and the address of the raw Lean file: read the statement there before relying on the description | computed |
| `base_library_lookup` | for theorems that answer a need in full or as a special case: the declaration of Mathlib that a stronger model named for the fact, how the model says the two relate (`same`, `library_is_more_general`, `library_is_a_special_case`), whether a short proof of the theorem from that declaration compiled (then the relation is certified), and whether the declaration exists in Mathlib on the day of the check | GPT-6.2 Sol; the Lean compiler; a search of current Mathlib |
| `in_base_library`, `base_library_match`, `base_library_search` | whether library search or one step of automation proves the statement from Mathlib (`not found by checks` is not `absent`), a certified match if a deeper lookup found one, and a ready search of Mathlib by the objects of the statement | the Lean compiler |
| `proof_needs_only_base_library`, `proof_axioms`, `take_out` | whether the theorem compiles with its own proof on Mathlib alone, the axioms Lean reports, and the command that writes it out of your copy of the proof | the Lean compiler |
| `used_by_declarations_of_the_proof`, `copies_of_the_statement_in_the_proof` | how many declarations of the first release use the theorem, and how many cards state it word for word; null when the checks found the statement in the base library or the card could not be matched | computed |

## Taking a theorem into your own Lean project

`take_out` is the command for a record whose proof needs only the base library. It runs on your own copies:

```bash
# 1. get the Gleaner repository (the code repository that this dataset belongs to); scripts/gleaner_take.py is there
# 2. get the base library at the commit of this catalogue
git clone https://github.com/leanprover-community/mathlib4 && git -C mathlib4 checkout 31ce06eaadf4a200c0e1407c5f10953cf606b8f8 && (cd mathlib4 && lake exe cache get)
# 3. in the Gleaner repository:
python scripts/gleaner_take.py https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/0ca81d6329f57a9987329221c974350bdc370e4d/src <file> <line> --mathlib ../mathlib4 --out Taken.lean
```

The script writes `Taken.lean`: the theorem with its own proof, importing Mathlib alone, and says whether it compiles.
Given the address of the source as above, the script fetches the one file it needs, so step 2 needs only the base
library; a folder with your own copy of the proof works too. On a sample of 300 such theorems, all the files it
wrote compile. To only read a statement: `python scripts/gleaner_query.py statement <theorem>`. The proof was published without a licence, so
what you may do with the text you take out is for its authors to say.

## Judging what is new

The pack gives signals, not a verdict. A theorem that the checks did not find in the base library, that the proof
itself uses often, and whose need has a full statement is a good place to start. To judge it, read the Lean statement
at `raw_file`, line `line`. This dataset holds no source text, because the proof has no licence.

For an agent, a prompt that works from one pack: "Here is `<field>.jsonl` and this README. For each need, say which
theorems state the fact in full, whether the fact is in the standard literature of the field, and whether this formal
version is more general or more special than the textbook one. Fetch `raw_file` and read the statement at `line`
before you rely on `description`. List separately the needs with `need_assumes_riemann_hypothesis` true."

Counts for every field are in `index.json`.
