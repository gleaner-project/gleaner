# What the proof holds for operations research and integer programming

**In short:** Of the 30 facts on this list, the proof holds a full statement for 1 and a special case for 2. For 12 it holds only general lemmas, and for 15 no match was found. On its route, the proof relies on 1 published results that the field uses itself and 0 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 2 | 5 |
| only a lemma that a proof of it could use | 12 | 19 |
| no match found | 15 | 5 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Integer linear programming | 7 | 0 | 1 | 5 | 1 |
| Total unimodularity | 6 | 0 | 0 | 0 | 6 |
| Geometry of numbers | 6 | 1 | 1 | 3 | 1 |
| Combinatorial optimisation | 6 | 0 | 0 | 2 | 4 |
| Lenstra fixed-dimension ilp | 1 | 0 | 0 | 0 | 1 |
| Integer programming np-hardness | 1 | 0 | 0 | 1 | 0 |
| Cook et al. proximity | 1 | 0 | 0 | 1 | 0 |
| Matroid intersection polytope | 1 | 0 | 0 | 0 | 1 |
| Total dual integrality | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/integer-programming.needs.json` and `packs/integer-programming.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+integer-programming%3A+); the form asks for the same three things.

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

- **A definition:** [GLint](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SatakeDualWeyl/Statement.lean#L197) [definition that the proof introduces]. Unimodular matrices in GL_n(Z) are used for lattice reformulations and basis reduction in integer programming, for example Lenstra-type algorithms. In the proof: a definition of the proof that 2,060 declarations need; its statement needs 1 definitions of the proof.

One of the two models named 2 more; they are in `packs/integer-programming.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| C3 | [`exists_ne_zero_mem_norm_sq_le_gram_det_div_relIndex`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/MinkSat.lean#L288) | full statement | read against the Lean statement | not found in the base library by the checks | no |
| A7 | [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313) | special case | both models | not found in the base library by the checks | no |
| C1 | [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | yes |
| C1 | [`gtA_mink_pi_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L44) | special case | a stronger model, against the Lean statement | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_le_measure` in Mathlib as a more general fact (not certified) | no |
| C1 | [`measure_le_two_pow_mul_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L22) | special case | a stronger model, against the Lean statement | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | yes |
| C1 | [`minkowski_linear_forms`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsShortOfTraceDet.lean#L72) | special case | a stronger model, against the Lean statement | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | yes |
| C3 | [`gtA_mink_pi_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L44) | special case | read against the Lean statement | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_le_measure` in Mathlib as a more general fact (not certified) | no |
| C3 | [`gtA_mink_pi_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L26) | special case | read against the Lean statement | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | no |

## Every fact on the list

### Integer linear programming

**A1:** If max c^T x subject to Ax<=b has a finite optimum, then the dual min b^T y subject to A^T y=c, y>=0 is feasible with the same finite optimal value (strong duality).

Answer: no match found.

**A2:** For any real matrix A and vector b, either there exists x >= 0 such that A x = b, or there exists y such that A^T y >= 0 and b^T y < 0, but not both.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`dotProduct_mulVec_eq_transpose_mulVec`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/DotProductMulVecEqTransposeMulVec.lean#L84). Descriptions are in the pack.

**A3:** For any rational matrix A and rational vector b, the convex hull of the integer points in the polyhedron {x : A x <= b} is a rational polyhedron.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313). Descriptions are in the pack.

**A4:** For any rational polyhedron P, there exists a finite integer k such that the k-th Chvatal-Gomory closure of P equals the convex hull of the integer points in P.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313), [`exists_den`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/ThetaCharacteristicsIffTestFunctionThetaSeries.lean#L30), [`exists_pos_nat_clearing_rat_denominators`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsFiniteAdeleLikePairElementary.lean#L16). Descriptions are in the pack.

**A5:** Every pointed rational polyhedral cone has a unique minimal finite Hilbert basis of integer vectors, and every integer vector in the cone is a non-negative integer combination of it.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313). Descriptions are in the pack.

**A6:** Carathéodory: a point in the convex hull of S in R^n is a convex combination of at most n+1 points of S.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_indep_rep`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/ConvexCones/VoronoiFanIsPolyhedral.lean#L577), [`simplex_point_mem_of_convex_of_vertices_mem`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/WhittakerSmoothForms/ActHomApply.lean#L409). Descriptions are in the pack.

**A7:** Minkowski-Weyl: a subset of R^n is a polyhedron (finite intersection of closed half-spaces) iff it equals conv(finite set) + cone(finite set).

Answer: a special case.

- [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313) (a special case; judged by both models; not found in the base library by the checks): Let n be a natural number and let A and V be finite sets of integer vectors in n-dimensional space. Then there exist finitely many nonnegative integer vectors v_1, ..., v_r such that the real nonnegative vectors t satisfying a·t ≤ 0 for all a in A and b·t = 0 for all b in V are exactly the nonnegative real combinations of the v_k, and every nonnegative integer vector t satisfying the same constraints is a positive integer multiple of a nonnegative integer combination of the v_k.
- Lemmas that a proof could use (1): [`seg_mem_cone`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/ConvexCones/VoronoiFanIsPolyhedral.lean#L642). Descriptions are in the pack.

### Total unimodularity

**B1:** An integer matrix A is totally unimodular iff for every integer vector b the polyhedron {x>=0: Ax<=b} is integral (Hoffman-Kruskal).

Answer: no match found.

**B2:** A matrix A with entries in {-1,0,1} is totally unimodular iff every subset R of its columns can be partitioned into R1, R2 such that the sum of columns in R1 minus the sum in R2 has entries in {-1,0,1} (Ghouila-Houri); the row version also holds.

Answer: no match found.

**B3:** The vertex-edge incidence matrix of an undirected graph is totally unimodular iff the graph is bipartite.

Answer: no match found.

**B4:** The vertex-arc incidence matrix of any directed graph is totally unimodular.

Answer: no match found.

**B5:** The convex hull of the n by n permutation matrices is the set of all n by n doubly stochastic matrices.

Answer: no match found.

**B6:** Seymour: every totally unimodular matrix can be built from network matrices, their transposes, and the two 5x5 matrices via 1-, 2-, 3-sums (a decomposition into graphic, cographic, and R10 pieces).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The two 5x5 matrices are not identified. Seymour's theorem as Schrijver states it also allows the elementary operations (19.4) and puts a size condition on the summands; the statement mentions only transposition and the 1-, 2- and 3-sums, so it is not fully specified. A precise statement, proposed by a model: (Seymour; Schrijver Thm 19.6) A matrix is totally unimodular if and only if it can be obtained from network matrices and the two 5x5 {0,±1} matrices M1, M2 of (19.5), which represent R10, by repeatedly applying the following. First, the operations (19.4): permuting rows or columns, transposing, multiplying a row or column by −1, pivoting, adding a row or column with at most one nonzero entry (±1), and duplicating a row or column. Second, the 1-, 2- and 3-sums, each applied only when both summands have at least 4 rows plus columns. Not yet confirmed by a person of the field.

### Geometry of numbers

**C1:** Minkowski's convex body theorem: a centrally symmetric convex body of volume greater than 2^n det(L) contains a nonzero lattice point; for compact K, volume at least 2^n det(L) suffices.

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says that L is a full-rank lattice in R^n or that n is the dimension. It also does not say that the centre of symmetry is the origin. A body symmetric about another point can avoid every lattice point: the rectangle (-3,3)×(0.1,0.9) in R^2 is symmetric about (0, 1/2), has area 4.8 > 4, and contains no point of Z^2. In geometry of numbers 'centrally symmetric' often means K = -K, so I read this as missing hypotheses rather than a false statement. A precise statement, proposed by a model: Let L be a full-rank lattice in R^n and K ⊂ R^n a convex set symmetric about the origin (x ∈ K implies -x ∈ K). If vol(K) > 2^n det(L), then K contains a nonzero point of L. If K is moreover compact, vol(K) ≥ 2^n det(L) suffices. Not yet confirmed by a person of the field.

- [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let N be a positive integer and let Λ be a full-rank discrete lattice in N-dimensional Euclidean space, with covolume (fundamental domain volume) V. Let R be a nonnegative real number such that V times 2^N is less than R^N times the volume of the unit ball in dimension N. Then Λ contains a nonzero vector whose Euclidean length is less than R.
- [`gtA_mink_pi_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L44) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_le_measure` in Mathlib as a more general fact (not certified)): Let n be a positive natural number, let B be a basis of real n-dimensional space R^n, and let t be a positive real with |det B| at most t^n. Then there exists a nonzero vector in the integer lattice spanned by B whose Euclidean norm is at most t.
- [`measure_le_two_pow_mul_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L22) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let E be a finite-dimensional real vector space, L a lattice in E, and μ an additive Haar measure on E. If a convex set s, symmetric about the origin, contains no nonzero point of L, then the μ-measure of s is at most 2 to the power of the dimension of E, times the covolume of L with respect to μ.
- [`minkowski_linear_forms`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsShortOfTraceDet.lean#L72) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let A be a real square matrix, indexed by a finite set, whose determinant is nonzero, and let t be a positive real number with the absolute value of the determinant less than t raised to the number of indices. Then there is a nonzero integer vector z such that, for every column index j, the absolute value of the sum of z_i times A_{ij} over i is less than t.
- Lemmas that a proof could use (3): [`covolume_le_sum_volume_of_cover`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/RegulatorLeSumSmallIdealsInClass.lean#L38), [`gtA_mink_pi_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L26), [`volume_ball_half_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PMinkowskiCount.lean#L47). Descriptions are in the pack.

**C2:** Minkowski's second theorem: (2^n/n!) det(L)/vol(K) <= lambda_1...lambda_n <= 2^n det(L)/vol(K).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. None of L, K or λ_i is defined. The theorem needs L to be a full-rank lattice in R^n and K a compact convex body with nonempty interior that is symmetric about the origin, with λ_1 ≤ … ≤ λ_n the successive minima of K with respect to L. Without symmetry or convexity the inequalities can fail. A precise statement, proposed by a model: Let L ⊂ R^n be a full-rank lattice and K ⊂ R^n a compact convex body with nonempty interior, symmetric about the origin. Let λ_i = min{λ > 0 : λK contains i linearly independent vectors of L} be the successive minima of K with respect to L. Then (2^n/n!)·det(L) ≤ λ_1λ_2⋯λ_n·vol(K) ≤ 2^n·det(L). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (5): [`UpperTheory.V.KT.gramlow_fin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HermiteNormalForms/Gramlow.lean#L11), [`exists_ne_zero_mem_fractionalIdeal_place_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HeightProofs/AnisotropicFiniteLengthsOfShortLatticeVector.lean#L40), [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239), [`measure_le_two_pow_mul_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L22) and 1 more. Descriptions are in the pack.

**C3:** In any n-dimensional lattice L, there exists a nonzero vector of Euclidean norm at most sqrt(n) * det(L)^(1/n).

Answer: a full statement.

- [`exists_ne_zero_mem_norm_sq_le_gram_det_div_relIndex`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/MinkSat.lean#L288) (a full statement; read against the Lean statement; not found in the base library by the checks): Let E be a real inner product space, N a positive natural number, and w_1, ..., w_N linearly independent vectors in E lying in an additive subgroup Λ of E, with the index of the subgroup generated by the w_i in Λ nonzero. Then there is a nonzero vector v in Λ whose squared norm is at most N times the N-th root of the Gram determinant of the w_i divided by the square of that index.
- [`gtA_mink_pi_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L44) (a special case; read against the Lean statement; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_le_measure` in Mathlib as a more general fact (not certified)): Let n be a positive natural number, let B be a basis of real n-dimensional space R^n, and let t be a positive real with |det B| at most t^n. Then there exists a nonzero vector in the integer lattice spanned by B whose Euclidean norm is at most t.
- [`gtA_mink_pi_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L26) (a special case; read against the Lean statement; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let B be a basis of real n-dimensional space R^n, and let t be a positive real number such that the absolute value of the determinant of the matrix of B is less than t^n. Then there exists a nonzero vector in the Z-span of the basis vectors whose norm is less than t.
- Lemmas that a proof could use (4): [`exists_ne_zero_mem_fractionalIdeal_place_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HeightProofs/AnisotropicFiniteLengthsOfShortLatticeVector.lean#L40), [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239), [`measure_le_two_pow_mul_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L22), [`volume_ball_half_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PMinkowskiCount.lean#L47). Descriptions are in the pack.

**C4:** For any LLL-reduced basis (b_1, ..., b_n) of a lattice L with parameter delta = 3/4, the first basis vector satisfies ||b_1|| <= 2^((n-1)/2) lambda_1(L), where lambda_1(L) is the length of a shortest nonzero vector in L.

Answer: no match found.

**C5:** Flatness theorem: a convex body in R^n containing no integer points has lattice width at most w(n), where w depends only on n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`exists_short_notMem`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsBoundedUnitary.lean#L25), [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181), [`gtB_dual_short`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L92), [`minkowski_linear_forms`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsShortOfTraceDet.lean#L72). Descriptions are in the pack.

**C6:** Every rational full-row-rank matrix A has a unique Hermite normal form [H 0] = A U with U unimodular, H lower triangular, non-negative, with each diagonal entry strictly greater than the other entries in its row.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`exists_hermite_normal_form_coords`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/UnramifiedIntegrals/ModGmForm.lean#L107), [`exists_unitri`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/ExistsRowTermOfLocalCompletionsTermsStatement.lean#L401), [`upperTriangular_mul_and_diag`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CountTermsGramClassOverSublatticeStatement.lean#L551). Descriptions are in the pack.

### Combinatorial optimisation

**D1:** In any directed network with non-negative arc capacities, the maximum value of an s-t flow equals the minimum capacity of an s-t cut.

Answer: no match found.

**D2:** In any bipartite graph, the maximum size of a matching equals the minimum size of a vertex cover.

Answer: no match found.

**D3:** A bipartite graph with bipartition (X, Y) has a matching that covers X if and only if for every subset S of X, the neighborhood of S has size at least |S|.

Answer: no match found.

**D4:** For any two matroids M1 and M2 on the same ground set E with rank functions r1 and r2, the maximum size of a common independent set equals the minimum of r1(U) + r2(E minus U) over all subsets U of E.

Answer: no match found.

**D5:** Edmonds: the matching polytope is {x>=0: x(δ(v))<=1 for all v, x(E[S])<=(|S|-1)/2 for all odd S}.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`pivot`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UnramifiedDepth/DropLevelsBasic.lean#L59). Descriptions are in the pack.

**D6:** Dilworth's theorem: in a finite poset, the maximum antichain size equals the minimum number of chains in a chain partition.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_least`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SignConeWeightIndicatorStatement.lean#L24). Descriptions are in the pack.

### Lenstra fixed-dimension ilp

**R1:** Integer linear programming feasibility is solvable in polynomial time when the dimension is fixed.

Answer: no match found.

### Integer programming np-hardness

**R2:** Integer linear programming feasibility is NP-complete.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313). Descriptions are in the pack.

### Cook et al. proximity

**R3:** For ILP with an optimal LP vertex, an integer optimum exists within distance n*Delta (infinity-norm) of it, where Delta is the max subdeterminant.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement leaves out the hypothesis that the integer program has an optimal solution, and the bound can fail without it. It also never says that A is integral or what form the program takes (max cx subject to Ax ≤ b), and Δ is only meaningful under that setup. A precise statement, proposed by a model: Let A be an integral m×n matrix and let Δ be the maximum absolute value of a square subdeterminant of A. Suppose both max{cx : Ax ≤ b} and max{cx : Ax ≤ b, x ∈ Z^n} have optimal solutions. Then for every optimal LP solution x* there is an optimal integer solution z* with ||x* − z*||_∞ ≤ nΔ (and conversely, for every optimal integer solution there is an optimal LP solution within that distance). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`minkowski_linear_forms`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsShortOfTraceDet.lean#L72). Descriptions are in the pack.

### Matroid intersection polytope

**R4:** The common independent set polytope of two matroids is the intersection of their independence polytopes and is integral.

Answer: no match found.

### Total dual integrality

**R5:** If Ax<=b is TDI and b integral then {x: Ax<=b} is an integral polyhedron.

Answer: no match found.
