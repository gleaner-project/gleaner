# Case study: one search turns the only axiom of a machine-learning project into a theorem

A Lean project about world models in machine learning accepts one mathematical fact without proof, as an axiom, because the library Mathlib does not have it. A search in the Gleaner catalogue finds this fact already proved inside the Lean proof of the Riemann Hypothesis. With the theorem in place of the axiom, all 37 theorems of the project rest on Lean's own three axioms alone.

![Before: one of the 37 theorems of the project uses Hadamard's inequality, which is accepted without proof. A search in the Gleaner catalogue finds this fact, proved inside the proof of the Riemann Hypothesis. After: every theorem rests on Lean's own axioms alone.](../../docs/figures/case_axiom.png)

| | Before | After |
|---|---|---|
| Axioms that the project adds to Lean's own | Hadamard's inequality | none |
| Theorems that rest on Lean's own axioms alone | 36 of 37 | 37 of 37 |

**Do the same with your project.** One command lists the axioms of a Lean project and searches the catalogue for each of them. It needs Python and nothing else:

```bash
git clone https://github.com/gleaner-project/gleaner
python gleaner/scripts/gleaner_axioms.py path/to/your/lean/project
```

**Or hand it to your AI agent.** Paste this:

```text
Clone https://github.com/gleaner-project/gleaner and read its AGENTS.md. Run scripts/gleaner_axioms.py on my Lean project.
For each axiom that a theorem of the catalogue matches, read the Lean statement of the theorem, replace the axiom by a
theorem with the same statement, and build the project. Show me the output of #print axioms before and after.
```

## The project

Fabio Arnez and Alexandra Gomez-Villa study JEPA, a family of machine-learning methods that learn a model of the world by predicting what comes next in a compact internal representation ([arXiv:2607.13612](https://arxiv.org/abs/2607.13612)). They checked the derivations of their paper in Lean and published the code ([sigreg-vfe-correspondence-lean](https://github.com/FabioArnez/sigreg-vfe-correspondence-lean)). One step uses Hadamard's inequality: the determinant of a positive semidefinite matrix is at most the product of its diagonal entries. Mathlib does not have it, so the project declares it as an axiom, a statement that Lean accepts without proof, and says so clearly in the paper:

```lean
axiom hadamard_det_le_prod_diag {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ)
    (hA : A.PosSemidef) : A.det ≤ ∏ i, A i i
```

## The search

`gleaner_axioms.py` reads the project, takes the words from the documentation of the axiom, and searches the catalogue. The first card is the fact itself:

| Card | What it says |
|---|---|
| [`posSemidef_real_det_le_prod_diag`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CongruentTupleUnimodularImageOrLarge.lean#L170) | For every nonnegative integer m and every real positive semidefinite m × m matrix G, the determinant of G is at most the product of its diagonal entries. |

The theorem stands in a file about divisors, in a proof with 569,589 theorems, where a person who works on world models would hardly look for it.

## The replacement

The project gains one file, [`HadamardDiag.lean`](HadamardDiag.lean), and the axiom becomes a theorem with the same statement. The theorems that used the axiom stay as they are:

```lean
theorem hadamard_det_le_prod_diag {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ)
    (hA : A.PosSemidef) : A.det ≤ ∏ i, A i i :=
  Gleaner.det_le_prod_diag_of_posSemidef A hA
```

The file holds the theorem with its proof. It imports Mathlib alone and compiles with Lean and Mathlib v4.32.0 and v4.35.0, so any project can copy it. The proof comes from the readable edition of the Riemann Hypothesis proof, [grh-lean](https://github.com/lsernau/grh-lean), which has the Apache License 2.0; keep the notice at the top of the file when you copy it.

[`reproduce.py`](reproduce.py) repeats the case from the start: it fetches the project at the commit we used, builds it, replaces the axiom, builds it again, and compares the axioms that each theorem rests on. [`result.json`](result.json) is its output.

## What works well when you search

- **Search for the fact in one sentence.** A name such as "Hadamard inequality" leads first to another form of the inequality, the one with the lengths of the rows, and about 20 more lines of Lean are needed to get from there to this axiom. The sentence of the fact leads to the theorem that fits as it stands.
- **Read the Lean statement before you use a card.** `python scripts/gleaner_query.py statement <id>` shows it.
- **Look at the licence.** The version of the proof that the catalogue describes has no licence. For a public project, look for the same fact in the readable edition; [its theorems that Mathlib alone can state](../../results/grh-lean-72fead1/standalone_statements.csv) are in this repository.

## Tell us

Did a theorem of the catalogue close an axiom in your project, or did you look for a fact and not find it? [Open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=axiom.md) with the axiom and the card. We add your project to this page with your name, and the facts that were not found show what the next catalogues should cover.

## The record for machines

[`case.json`](case.json) states the case in fixed fields: the project, the axiom, the cards, the files, and the numbers with their source.

To cite the case, cite the Gleaner paper, [arXiv:2612.18066](https://arxiv.org/abs/2612.18066), and the paper of the project, [arXiv:2607.13612](https://arxiv.org/abs/2607.13612).
