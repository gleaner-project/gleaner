# What the proof holds for coding theory

**In short:** Of the 29 facts on this list, the proof holds a full statement for 1 and a special case for 0. For 14 it holds only general lemmas, and for 14 no match was found. On its route, the proof relies on 2 published results that the field uses itself and 1 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 0 | 2 |
| only a lemma that a proof of it could use | 14 | 20 |
| no match found | 14 | 6 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Bounds on codes | 8 | 0 | 0 | 5 | 3 |
| Linear and cyclic codes | 6 | 0 | 0 | 4 | 2 |
| Algebraic-geometry codes | 2 | 0 | 0 | 0 | 2 |
| Lattice codes | 3 | 1 | 0 | 2 | 0 |
| Information theory and decoding | 5 | 0 | 0 | 2 | 3 |
| Plotkin and elias bounds | 1 | 0 | 0 | 0 | 1 |
| Delsarte linear programming | 1 | 0 | 0 | 0 | 1 |
| Bch decoding | 1 | 0 | 0 | 1 | 0 |
| Johnson bound | 1 | 0 | 0 | 0 | 1 |
| Macwilliams identity | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/coding-theory.needs.json` and `packs/coding-theory.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+coding-theory%3A+); the form asks for the same three things.

A maintainer adds the note to the record with your name, or without a name if you prefer, and the page then prints it under the fact.

## The main results of the proof and this field

- `riemannHypothesis`: The Riemann hypothesis, in the formulation of the base library (Mathlib's `RiemannHypothesis`): every zero of the Riemann zeta function other than the trivial zeros has real part 1/2.
- `riemannZeta_eq_zero_re`: The same fact written out: if zeta(s) = 0, s is not one of -2, -4, -6, ... and s is not 1, then the real part of s is 1/2.
- `LFunction_ne_zero_of_half_lt_re`: For every Dirichlet character chi modulo N, the Dirichlet L-function L(chi, s) has no zero with real part greater than 1/2 (for the trivial character the point s = 1 is excluded).
- `LFunction_eq_zero_re`: The generalised Riemann hypothesis for Dirichlet L-functions: for every Dirichlet character chi, every zero of L(chi, s) with real part strictly between 0 and 1 has real part 1/2.
- `LFunction_eq_zero_re_of_isPrimitive`: The same statement for primitive Dirichlet characters.

No fact on this list is stated in the literature under the Riemann hypothesis. The list was not drafted to find such facts.

## On the route of the proof

The facts above were looked up among the theorems that can be stated with the base library alone. The proof does its own mathematics elsewhere: it relies on 460 published results and states each as a named proposition. Stating is not proving: for 190 of them the proof holds a theorem with exactly that statement, for 207 a theorem that derives the result from hypotheses, and 63 are only stated; each entry below says which. Two models were asked which of these results the field uses, and the same for the theorems of the main line (levels 0 to 6) and for the 100 most needed definitions of the proof. The titles and descriptions were written by a model, and whether a formal statement matches the published result is for a reader of the literature to judge.

What the field uses itself, named by both models:

- **A definition:** [dual](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/HermitianLattices/StatementLat.lean#L31) [definition that the proof introduces]. Dual lattices and self-dual lattices appear in lattice codes and in Construction A, which relates them to dual codes. In the proof: a definition of the proof that 5,489 declarations need; its statement needs 1 definitions of the proof.
- **A definition:** [IsUnimodular](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/HermitianLattices/StatementLat.lean#L37) [definition that the proof introduces]. Self-dual codes correspond to unimodular lattices via Construction A; hermitian unimodular lattices over rings of integers appear in code–lattice constructions. In the proof: a definition of the proof that 4,941 declarations need; its statement needs 2 definitions of the proof.

About objects the field works with, named by both models:

- **Derived from hypotheses, not proved outright:** [Successive minima transference inequality for lattices and their duals](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/BesselIntegrals/ExistsLinearIndependentNormLe.lean#L10). Lattices and their duals appear in the study of lattice codes and dual code relations, where successive minima control packing and decoding properties. In the proof: a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement; its statement needs 4 definitions of the proof.

One of the two models named 32 more; they are in `packs/coding-theory.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| D1 | [`measure_le_two_pow_mul_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L22) | full statement | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | yes |
| D1 | [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |
| D1 | [`gtA_mink_pi_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L26) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | no |
| D1 | [`hmk_box`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/AdelicClassFiniteness/HmkFactor.lean#L36) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | no |

## Every fact on the list

### Bounds on codes

**A1:** Singleton bound: M <= q^(n-d+1), valid for d>=1; this is correct as stated.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The inequality is the correct Singleton bound, but the statement never says what M, q, n and d are. It does not even mention a code, so it is not a self-contained theorem. The phrase "this is correct as stated" adds nothing that can be checked. A precise statement, proposed by a model: Let C be a block code of length n over an alphabet of size q, with M ≥ 1 codewords and minimum Hamming distance d, where 1 ≤ d ≤ n. Then M ≤ q^(n−d+1). For a linear [n,k,d]_q code this reads k ≤ n−d+1. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`encard_le_pow_of_rel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/UniformAllNormHeightBoundStatement.lean#L1149). Descriptions are in the pack.

**A2:** For any q-ary code of length n, size M, and minimum Hamming distance d, M * sum_{i=0}^{floor((d-1)/2)} C(n, i) * (q - 1)^i <= q^n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`ncard_biUnion_finset`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/UnimodularClassRepresentatives/RelIndexEqOfCover.lean#L94). Descriptions are in the pack.

**A3:** For any q-ary code of length n, size M, and minimum Hamming distance d satisfying d > (1 - 1/q) * n, M <= floor(d / (d - (1 - 1/q) * n)).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`sum_le_sqrt_card_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/NormLineSectionPow.lean#L73). Descriptions are in the pack.

**A5:** Gilbert bound: there exists a q-ary code of length n, min distance at least d, with M >= q^n / sum_{i=0}^{d-1} C(n,i)(q-1)^i.

Answer: no match found.

**A6:** For any prime power q and positive integers k <= n and d such that sum_{i=0}^{d-2} C(n-1, i) * (q - 1)^i < q^(n - k), there exists a q-ary linear [n, k, d'] code with minimum Hamming distance d' >= d.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_linearIndependent_of_pow_le_card_zmod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsIndependentFrobSolutionsCrisProof.lean#L54). Descriptions are in the pack.

**A7:** For any q-ary linear [n, k, d] code with k >= 1, the length n satisfies n >= sum_{i=0}^{k-1} ceil(d / q^i).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`ceil_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/LevelLetterCocycles/RepresentationCongruences/ArcLengthFourDenominator.lean#L52). Descriptions are in the pack.

**A8:** For any binary constant-weight code of length n, weight w, and minimum Hamming distance 2*delta, if w^2 > n * (w - delta), then its maximum size A(n, 2*delta, w) satisfies A(n, 2*delta, w) <= floor(n * delta / (w^2 - n * (w - delta))).

Answer: no match found.

**A9:** For any rate R in (0, 1) and prime power q, there exists an infinite family of q-ary concatenated linear codes with rate R and relative minimum distance delta >= max_{R <= r <= 1} (1 - R/r) * H_q^(-1)(1 - r), where H_q is the q-ary entropy function.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the Zyablov bound, but it is stated without the usual slack term ε > 0 (or an o(1) term). Concatenated codes are only known to achieve the bound up to such a term at finite lengths: rounding, the inner GV-type argument, and the requirement that the rate equal R exactly all lose a vanishing amount. So the inequality as written, without ε and for every code in the family, is not the known theorem. A precise statement, proposed by a model: For every rate R in (0,1), every prime power q and every ε > 0, there is an infinite family of q-ary concatenated linear codes (outer Reed–Solomon codes over F_{q^k}, inner linear codes meeting the GV bound) with rate at least R and relative distance at least max_{R ≤ r ≤ 1} (1 − R/r)·(H_q^{-1}(1 − r) − ε). Here H_q^{-1} is the inverse of the q-ary entropy function on [0, 1 − 1/q]. Not yet confirmed by a person of the field.

### Linear and cyclic codes

**B1:** For any q-ary linear [n, k] code C, its dual code C^perp is a linear [n, n - k] code.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`finrank_add_finrank_orthogonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/MaximalIsotropicDoubledGraphOrIsotropic.lean#L34), [`finrank_add_le_of_perp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/LeviChartRegularityStatementHolds.lean#L78), [`finrank_annihilator_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/HyodoStatement.lean#L358), [`finrank_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FinrankOrth.lean#L87). Descriptions are in the pack.

**B2:** A linear code C with parity-check matrix H has minimum Hamming distance at least d if and only if every d - 1 columns of H are linearly independent.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`indep_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/EigenKillSet.lean#L367), [`linearIndependent_col_iff_mulVec_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/PAdicHodge/SlopeCauchyBinet.lean#L216). Descriptions are in the pack.

**B3:** For any q-ary linear [n, k] code C with weight enumerator W_C(x, y), the weight enumerator of its dual code C^perp satisfies W_{C^perp}(x, y) = q^(-k) * W_C(x + (q - 1)*y, x - y).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`card_mul_card_perp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/UnramifiedOrthogonalityHolds.lean#L451), [`dual_expand`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/DualLatticePointUniversal.lean#L187). Descriptions are in the pack.

**B4:** A linear code C of length n over F_q is cyclic if and only if, under the correspondence (c_0, ..., c_{n-1}) -> c_0 + c_1*x + ... + c_{n-1}*x^(n-1), C is an ideal in the quotient ring F_q[x] / (x^n - 1).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`cyclic_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CharacterTheory/EndomorphismMassMobiusInverseMonicEq.lean#L300). Descriptions are in the pack.

**B5:** Let C be a cyclic code of length n over F_q with gcd(n, q) = 1 and generator polynomial g(x). If there exist integers b and delta >= 1 and a primitive n-th root of unity alpha in an extension field of F_q such that g(alpha^i) = 0 for all i in {b, b + 1, ..., b + delta - 2}, then the minimum Hamming distance of C is at least delta.

Answer: no match found.

**B6:** For any prime power q, length n <= q, and dimension 1 <= k <= n, a Reed-Solomon code of length n and dimension k over F_q has minimum Hamming distance d = n - k + 1, achieving the Singleton bound.

Answer: no match found.

### Algebraic-geometry codes

**C1:** Let X be a smooth projective curve of genus g over F_q, P_1, ..., P_n distinct F_q-rational points, and G a divisor on X with support disjoint from {P_1, ..., P_n} such that 2*g - 2 < deg(G) < n. Then the algebraic-geometry code C_L(D, G) has dimension k = deg(G) + 1 - g and minimum Hamming distance d >= n - deg(G).

Answer: no match found.

**C2:** For q=p^(2m)>=49 there exist infinite families of q-ary linear codes with rate R >= 1 - delta - 1/(sqrt(q)-1) (Tsfasman-Vladut-Zink), exceeding GV on an interval.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbol delta is never defined. The statement does not say that the codes have relative minimum distance at least delta, that their lengths tend to infinity, or for which range of delta the bound holds. Without these, the rate bound has no content. A precise statement, proposed by a model: Let q be a square prime power with q >= 49. For every delta with 0 < delta < 1 - 1/(sqrt(q)-1), there is a sequence of q-ary linear codes (algebraic-geometry codes from curves attaining the Drinfeld–Vladut bound) whose lengths tend to infinity, whose relative minimum distance is at least delta, and whose rate R satisfies R >= 1 - delta - 1/(sqrt(q)-1) asymptotically. This bound exceeds the Gilbert–Varshamov bound 1 - H_q(delta) on an open interval of delta. Not yet confirmed by a person of the field.

### Lattice codes

**D1:** For any full-rank lattice L in R^n and any convex, origin-symmetric body K subset R^n with volume vol(K) > 2^n * det(L), K contains at least one nonzero lattice point of L.

Answer: a full statement.

- [`measure_le_two_pow_mul_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L22) (a full statement; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let E be a finite-dimensional real normed vector space with its Borel σ-algebra, L a discrete lattice spanning E, and μ an additive Haar measure on E. If s is a convex subset of E symmetric about the origin and contains no nonzero point of L, then μ(s) is at most 2^(dim E) times the covolume of L with respect to μ.
- [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let N be a positive integer, Λ a discrete full-rank lattice in N-dimensional Euclidean space, and R a nonnegative real number. If Rⁿ (√π)ⁿ/Γ(N/2 + 1), with n = N, is strictly greater than 2ⁿ times the covolume of Λ, then Λ contains a nonzero vector of Euclidean norm strictly less than R.
- [`gtA_mink_pi_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L26) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let n be a natural number, B a basis of ℝⁿ, and t a positive real number. If the absolute determinant of the matrix formed by the basis vectors is less than tⁿ, then their integer span contains a nonzero vector x whose supremum norm is less than t.
- [`hmk_box`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/AdelicClassFiniteness/HmkFactor.lean#L36) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let N be a positive integer and B a real N × N matrix with nonzero determinant. Then there exists a nonzero integer vector c of length N such that every coordinate of Bc has absolute value at most 2|det B|^(1/N).
- Lemmas that a proof could use (1): [`minkowski_linear_forms`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsShortOfTraceDet.lean#L72). Descriptions are in the pack.

**D2:** Minkowski-Hlawka: for n>=2 there exists a lattice with packing density Delta(L) >= zeta(n)/2^(n-1).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`one_le_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CovolumeReferenceLatticeStabiliserBounds.lean#L347), [`volume_ball_half_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PMinkowskiCount.lean#L47). Descriptions are in the pack.

**D3:** Kabatiansky-Levenshtein: (1/n) log_2 Delta_n <= -0.599 + o(1) as n -> infinity.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bound itself is right, but the statement never says what Delta_n is. It should state that Delta_n is the maximal density of a sphere packing in Euclidean space R^n (the bound holds for all packings, not just lattice packings). In a coding-theory catalogue the symbol could otherwise be read as some code parameter. A precise statement, proposed by a model: Let Delta_n be the supremum of the densities of all sphere packings in R^n (the fraction of space covered by non-overlapping equal balls). Then Kabatiansky and Levenshtein (1978) showed (1/n) log_2 Delta_n <= -0.599 + o(1) as n -> infinity, i.e., Delta_n <= 2^{-0.599 n (1+o(1))}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`tendsto_zero_of_eventually_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/BoundedEquivariantMapSmoothContinuousSeminormBou.lean#L1019). Descriptions are in the pack.

### Information theory and decoding

**E1:** For any discrete memoryless channel with capacity C, for every rate R < C there exists a sequence of codes of rate at least R whose decoding error probability tends to 0 as the block length tends to infinity; conversely, for any R > C, the error probability is bounded away from 0.

Answer: no match found.

**E2:** For any i.i.d. discrete source with entropy H, for every rate R > H there exists a sequence of source codes of rate at most R with error probability tending to 0 as block length tends to infinity; conversely, no code with rate R < H can achieve vanishing error probability.

Answer: no match found.

**E3:** A prefix code with lengths l_i exists iff Kraft sum q^(-l_i) <= 1; every uniquely decodable code satisfies it (McMillan).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbol q is never defined; it should be the size of the code alphabet, with the l_i positive integers. The statement also packs two distinct theorems into one: Kraft's existence criterion for prefix codes and McMillan's inequality for uniquely decodable codes. A precise statement, proposed by a model: Let q ≥ 2 be the size of the code alphabet and let l_1, l_2, ... be a finite or countable list of positive integers. A q-ary prefix code with codeword lengths l_i exists if and only if Σ_i q^(-l_i) ≤ 1 (Kraft). Separately, the codeword lengths of every uniquely decodable q-ary code satisfy Σ_i q^(-l_i) ≤ 1 (McMillan), so uniquely decodable codes achieve no shorter lengths than prefix codes. Not yet confirmed by a person of the field.

**E4:** For any two discrete probability distributions P and Q on the same finite or countable alphabet, the Kullback-Leibler divergence D(P || Q) = sum_x P(x) * log(P(x) / Q(x)) >= 0, with equality if and only if P = Q.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`log_sum_ineq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Intersections/RegularizedCurvature.lean#L188), [`tsum_le_tsum_of_nonneg_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/OrbitValuationBounds/SummableTruncatedGeometric.lean#L80). Descriptions are in the pack.

**E5:** A code C with minimum Hamming distance d can uniquely correct up to floor((d - 1) / 2) Hamming errors, and cannot uniquely correct all error patterns of weight floor((d - 1) / 2) + 1.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`pairwiseDisjoint_balls`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HeightKernels/AssemblyAnalytic.lean#L452). Descriptions are in the pack.

### Plotkin and elias bounds

**R1:** Asymptotic Elias-Bassalygo and MRRW linear programming bounds on rate versus relative distance.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This names two different bounds but states neither: no inequality, no definition of rate or relative distance, no alphabet size, and no range of δ. As written it cannot be checked. A precise statement, proposed by a model: For binary codes, let A(n,d) be the largest size of a code of length n with minimum distance d, and let R(δ) = limsup_{n→∞} (1/n) log2 A(n,⌊δn⌋) for 0 ≤ δ ≤ 1/2, with H2 the binary entropy function. The Elias–Bassalygo bound states R(δ) ≤ 1 − H2((1 − √(1−2δ))/2). The (first) McEliece–Rodemich–Rumsey–Welch linear programming bound states R(δ) ≤ H2(1/2 − √(δ(1−δ))). Not yet confirmed by a person of the field.

### Delsarte linear programming

**R2:** Delsarte LP bound: code size bounded by LP over nonnegative distance distribution with nonnegative Krawtchouk transform.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It never fixes the ambient space (length n, alphabet size q), the minimum distance d, or how the distance distribution is normalized. It also omits the LP's constraints (A_0 = 1, A_i = 0 for 1 ≤ i < d), its objective, and the definition of the Krawtchouk polynomials. A precise statement, proposed by a model: Let C ⊆ F_q^n be a code with minimum distance d and distance distribution A_i = |C|^{-1}·#{(x,y) ∈ C^2 : d(x,y) = i}. Then |C| ≤ max Σ_{i=0}^n A_i over real A_0,…,A_n subject to: A_0 = 1; A_i = 0 for 1 ≤ i ≤ d−1; A_i ≥ 0; and Σ_{i=0}^n A_i K_k(i) ≥ 0 for k = 0,…,n. Here K_k(x) = Σ_j (−1)^j (q−1)^{k−j} C(x,j) C(n−x,k−j) is the Krawtchouk polynomial. Not yet confirmed by a person of the field.

### Bch decoding

**R3:** Berlekamp-Massey/Euclid decoding solves the key equation, correcting up to floor((d-1)/2) errors in O(n^2) operations.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says which codes it covers (GRS/Reed–Solomon or BCH codes with designed distance d). It also leaves "the key equation" undefined: the syndrome polynomial, the error-locator and error-evaluator polynomials, and the degree constraints are not given. As written it cannot be checked as a theorem. A precise statement, proposed by a model: Let C be a generalized Reed–Solomon code of length n and minimum distance d = n−k+1 over F_q, and let y = c + e with c in C and wt(e) ≤ ⌊(d−1)/2⌋. Then the key equation Λ(x)S(x) ≡ Ω(x) (mod x^{d−1}), with deg Ω < deg Λ ≤ ⌊(d−1)/2⌋ and Λ(0)=1, has a unique solution, namely the error-locator and error-evaluator polynomials of e. The Berlekamp–Massey algorithm, or the extended Euclidean algorithm applied to x^{d−1} and S(x), finds this solution in O(d^2) field operations, so e (and hence c) is recovered via Chien search and Forney's formula in O(n·d) = O(n^2) operations overall. The same holds for BCH codes, with d replaced by the designed distance. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`card_le_natDegree_of_eval_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/LocDensFFIn.lean#L57). Descriptions are in the pack.

### Johnson bound

**R4:** List decoding radius: Johnson bound ensures polynomial list size; Guruswami-Sudan decodes RS codes up to 1 - sqrt(R).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This packs two separate results into one line: the Johnson bound and the Guruswami–Sudan decoding radius. Neither is stated precisely. The Johnson radius 1 - sqrt(1-δ) is never given, 'polynomial list size' has no stated condition on the radius, and decoding 'up to 1 - sqrt(R)' omits that it means a fraction of errors strictly below that, asymptotically. A precise statement, proposed by a model: (Johnson bound) For any code of block length n and minimum distance d, every Hamming ball of radius e < n - sqrt(n(n-d)) contains at most poly(n) codewords. (Guruswami–Sudan 1999) For a Reed–Solomon code of length n and dimension k, there is a polynomial-time algorithm that, given a received word, outputs all codewords (polynomials of degree < k) that agree with it in more than sqrt((k-1)n) positions. In other words, it list-decodes fewer than n - sqrt((k-1)n) errors, a fraction approaching 1 - sqrt(R) for rate R = k/n, which is exactly the Johnson radius for RS codes. Not yet confirmed by a person of the field.

### Macwilliams identity

**R5:** Hamming weight enumerators of a code and its dual are related by the MacWilliams transform for nonlinear codes via distance distribution.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The MacWilliams identity relates the weight enumerators of a code and its dual only for linear codes. For a nonlinear code, the MacWilliams transform of the distance distribution gives a nonnegative "dual distance distribution" (Delsarte), not the weight enumerator of any dual code. The statement also runs the two facts together vaguely. A precise statement, proposed by a model: If C is a linear [n,k] code over F_q with weight enumerator W_C(x,y), then W_{C^⊥}(x,y) = (1/|C|) W_C(x+(q-1)y, x-y). For an arbitrary (possibly nonlinear) code C with distance distribution (A_i), the numbers B_k = (1/|C|) Σ_i A_i K_k(i), with K_k the Krawtchouk polynomials, are nonnegative (Delsarte), and they equal the weight distribution of C^⊥ when C is linear. Not yet confirmed by a person of the field.
