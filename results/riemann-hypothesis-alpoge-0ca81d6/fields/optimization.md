# What the proof holds for optimization

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 2. For 18 it holds only general lemmas, and for 10 no match was found. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 2 | 7 |
| only a lemma that a proof of it could use | 18 | 18 |
| no match found | 10 | 5 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Convex analysis | 6 | 0 | 1 | 5 | 0 |
| Duality and optimality | 6 | 0 | 0 | 5 | 1 |
| Linear and semidefinite programming | 6 | 0 | 1 | 4 | 1 |
| First-order methods | 7 | 0 | 0 | 1 | 6 |
| Fenchel-young inequality | 1 | 0 | 0 | 0 | 1 |
| Proximal operator | 1 | 0 | 0 | 1 | 0 |
| Descent lemma | 1 | 0 | 0 | 1 | 0 |
| Lower complexity bound | 1 | 0 | 0 | 0 | 1 |
| Second-order conditions | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/optimization.needs.json` and `packs/optimization.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. One person of the field (Junhao Chen) has read this page and left 14 notes, printed under the items they concern. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+optimization%3A+); the form asks for the same three things.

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

Both models named none for this field.

One of the two models named 6 more; they are in `packs/optimization.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| A1 | [`exists_dual`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsElementsSelmerFormsSmallCorank.lean#L73) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `Submodule.dualCoannihilator_dualAnnihilator_eq` (a proof compiled) | yes |
| C3 | [`sc_schur_posDef`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/SemiContractA.lean#L22) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |

## Every fact on the list

### Convex analysis

**A1:** If C is a nonempty closed convex subset of R^n and x is a point in R^n not in C, then there exists a nonzero vector a in R^n and a scalar b such that a^T x > b and a^T y <= b for all y in C.

Answer: a special case.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Mathlib at the base commit (31ce06eaadf4a200c0e1407c5f10953cf606b8f8) already proves the full separating hyperplane theorem for a closed convex set and a point outside it (geometric_hahn_banach_closed_point in Mathlib/Analysis/LocallyConvex/Separation.lean). Moreover, the listed special-case theorem exists_dual only separates a vector from a linear subspace and follows directly from Mathlib's Submodule.exists_dual_map_eq_bot_of_notMem (Mathlib/LinearAlgebra/Dual/Lemmas.lean, same commit), which is more direct than the lemma the page names.

- [`exists_dual`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsElementsSelmerFormsSmallCorank.lean#L73) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `Submodule.dualCoannihilator_dualAnnihilator_eq` (a proof compiled)): Let K be a field, V a vector space over K, and S a linear subspace of V. If u is a vector in V that does not belong to S, then there exists a K-linear functional φ on V such that φ(u) = 1 and φ vanishes on S.
- Lemmas that a proof could use (2): [`exists_min_norm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KFiniteVectorsDense.lean#L25), [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**A2:** Every point in the convex hull of a subset S of R^n can be written as a convex combination of at most n + 1 points of S.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Mathlib at the base commit (31ce06eaadf4a200c0e1407c5f10953cf606b8f8) already contains Caratheodory's theorem via convexHull_eq_union and eq_pos_convex_span_of_mem_convexHull in Mathlib/Analysis/Convex/Caratheodory.lean.

- Lemmas that a proof could use (2): [`exists_indep_rep`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/ConvexCones/VoronoiFanIsPolyhedral.lean#L577), [`simplex_point_mem_of_convex_of_vertices_mem`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/WhittakerSmoothForms/ActHomApply.lean#L409). Descriptions are in the pack.

**A3:** A proper function f is closed and convex if and only if f** = f; this is the Fenchel–Moreau theorem.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**A4:** If f and g are proper convex functions on R^n and the relative interiors of their effective domains intersect, then the subdifferential of f + g at any point x equals the Minkowski sum of the subdifferentials of f at x and g at x.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**A5:** A differentiable function f: R^n -> R is convex if and only if f(y) >= f(x) + grad f(x)^T (y - x) for all x, y in R^n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`line_deriv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/PluriharmonicCharts/TripleDeriv.lean#L36), [`snd_nonneg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/CentralCharts/ContDiffAtLogNorm.lean#L312). Descriptions are in the pack.

**A6:** Danskin's theorem: for f(x,z) continuous with f(·,z) convex and Z compact, g'(x;d) = max_{z in Z(x)} f_x'(x,z;d). It needs f differentiable in x, or a suitable continuity of the directional derivatives.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed imprecise as written. The symbols g and Z(x) are undefined, Z must be nonempty and compact, and for jointly continuous f(x, z) convex in x on an open convex set, the directional-derivative formula g'(x; d) = max_{z in Z(x)} f'_x(x, z; d) holds without differentiability in x, making the added remark misleading.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbols g and Z(x) are never defined (g(x) = max_{z∈Z} f(x,z) and Z(x) is the set of maximizers). The added remark is also misleading: under the stated convexity of f(·,z), the directional-derivative formula holds without any differentiability in x. For example, f(x,z) = |x| with Z = {0} gives g'(0;d) = |d| = f'(0,0;d). A precise statement, proposed by a model: Let Z be compact and f: R^n × Z → R continuous with f(·,z) convex for each z ∈ Z. Define g(x) = max_{z∈Z} f(x,z) and Z(x) = argmax_{z∈Z} f(x,z). Then g is convex and g'(x;d) = max_{z∈Z(x)} f'(x,z;d) for all x and d, where f'(x,z;d) is the directional derivative of f(·,z); if in addition each f(·,z) is differentiable, then ∂g(x) = conv{∇_x f(x,z) : z ∈ Z(x)}.

- Lemmas that a proof could use (2): [`hasDerivAt_local`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/HarishChandraModules/BesselParameterIntegrals/SmoothCyclicVectors/SmoothVec.lean#L69), [`line_deriv_eventually`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/AnalyticForms/PlurisubharmonicFunctions/PshRegMax.lean#L207). Descriptions are in the pack.

### Duality and optimality

**B1:** For any optimization problem with objective f_0, inequality constraints f_i(x) <= 0, and equality constraints h_j(x) = 0, the optimal value d* of the Lagrange dual problem satisfies d* <= p*, where p* is the primal optimal value.

Answer: no match found.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Incorrect as written (flagged by only one model, so not previously noted on this page). The statement does not specify that the primal is a minimization problem (for maximization the Lagrange dual gives an upper bound d* >= p*), nor does it state the common domain D or dual nonnegativity lambda >= 0.

**B2:** For a convex optimization problem with affine equality constraints and convex inequality constraints f_i(x) <= 0, if there exists a strictly feasible point x in the relative interior of the domain such that f_i(x) < 0 for all i, then strong duality holds and the dual optimum is attained when the primal optimal value is finite.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**B3:** For a differentiable convex optimization problem satisfying Slater's condition, a primal-dual pair (x*, lambda*, nu*) is optimal if and only if it satisfies primal feasibility, dual feasibility, complementary slackness, and stationarity of the Lagrangian.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Incomplete as written (missed by both automated checks). For KKT stationarity to be necessary at an optimum under Slater's condition, the objective and constraint functions must be differentiable on an open domain (typically R^n). Counterexample on a closed domain: minimizing f_0(x) = x over D = [0, 1] with no explicit inequality or equality constraints satisfies Slater's condition vacuously, yet the minimizer x* = 0 has grad f_0(0) = 1 != 0.

- Lemmas that a proof could use (1): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**B4:** If f: R^n -> R union {+infinity} and g: R^m -> R union {+infinity} are proper convex functions and A is an m by n matrix such that 0 is in the interior of (A dom f - dom g), then inf_x {f(x) + g(Ax)} = sup_y {-f*(-A^T y) - g*(y)}, and the supremum is attained if finite.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**B5:** For any matrix A in R^(m x n) and vector b in R^m, either there exists x >= 0 in R^n such that Ax = b, or there exists y in R^m such that A^T y >= 0 and b^T y < 0, but not both.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313). Descriptions are in the pack.

**B6:** Sion's minimax theorem: with X compact convex and Y convex, f(x,·) usc and quasiconcave in x, lsc and quasiconvex in y, then min_y max_x f = max_x min_y f; the usc/lsc conditions must be in the right variables.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed incorrect as written. Because Y is not assumed compact, min_y need not be attained (counterexample: f(x, y) = exp(-y) on X = [0, 1] and Y = [0, +infinity)); the conclusion must use inf_y. The statement also swaps the variable positions in its semicontinuity/quasiconcavity clause.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Y is not assumed compact, so the minimum over y need not be attained. The correct conclusion is inf_y max_x f = max_x inf_y f. The statement also garbles its hypotheses: it writes "f(x,·) usc ... in x", omits the topological vector space setting, and ends with the vague clause "must be in the right variables". A precise statement, proposed by a model: Let X be a compact convex subset and Y a convex subset of (Hausdorff) topological vector spaces, and let f: X×Y→ℝ be such that f(·,y) is upper semicontinuous and quasiconcave on X for each y∈Y, and f(x,·) is lower semicontinuous and quasiconvex on Y for each x∈X. Then max_{x∈X} inf_{y∈Y} f(x,y) = inf_{y∈Y} max_{x∈X} f(x,y).

- Lemmas that a proof could use (3): [`closed_exists_of_compact`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/CompactCellConvergence/ClosedExistsOfCompact.lean#L181), [`isOpen_inter_preimage`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/AnalyticForms/PlurisubharmonicFunctions/PshBasic.lean#L441), [`lowerSemicontinuousOn_sum_pos_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsDriftFunctionOrthonormalHermitianFrames.lean#L82). Descriptions are in the pack.

### Linear and semidefinite programming

**C1:** For a linear program in standard form, if both the primal and dual problems are feasible, then both have optimal solutions and their optimal objective values are equal.

Answer: no match found.

**C2:** If a linear program over a nonempty polyhedron containing no lines has a finite optimal value, then at least one optimal solution is a vertex (extreme point) of the polyhedron.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`basic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UnramifiedDepth/DropLevelsBasic.lean#L128). Descriptions are in the pack.

**C3:** For a symmetric block matrix M = [[A, B], [B^T, C]] where A is positive definite, M is positive semidefinite if and only if the Schur complement C - B^T A^(-1) B is positive semidefinite.

Answer: a special case.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed special cases against the Lean statements. Both sc_schur_posDef (complex block matrices) and schur_posDef (scaled 1-by-1 top-left block over R) prove only the forward implication for positive definite matrices, rather than the full positive semidefinite equivalence. Moreover, Matrix.PosDef.fromBlocks₁₁ in Mathlib gives the full positive-definite equivalence at the same base commit (31ce06eaadf4a200c0e1407c5f10953cf606b8f8).

- [`sc_schur_posDef`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/SemiContractA.lean#L22) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let k and m be finite index sets, and let A, B, and D be complex matrices indexed by k × k, k × m, and m × m, respectively. If A and the block matrix with rows (A, B) and (Bᴴ, D) are positive definite, where Bᴴ denotes the conjugate transpose of B, then the Schur complement D − BᴴA⁻¹B is positive definite.
- Lemmas that a proof could use (2): [`schur`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TopDegreeDensityBaseFormTimesFibreClass.lean#L322), [`schur_posDef`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsSmulEqSumVecMulVecSpanningFamily.lean#L74). Descriptions are in the pack.

**C4:** If the SDP primal and dual are both strictly feasible, strong duality holds and both optimal values are attained.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`trace_mul_nonneg_of_posSemidef`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/StarInvMulVecDotProductMulVecInvMulVec.lean#L67). Descriptions are in the pack.

**C5:** Every doubly stochastic n by n matrix is a convex combination of n by n permutation matrices.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_comb`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsElementsSelmerFormsSmallCorank.lean#L155). Descriptions are in the pack.

**C6:** For a polyhedron P = {x in R^n : Ax <= b} that is nonempty, there exists a constant c > 0 depending only on A such that for every x in R^n, the distance from x to P is at most c times the norm of the positive part (Ax - b)_+.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/UnramifiedAwayFromLOfTwistedShapiroLimit.lean#L74), [`exists_le_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/LocalisedIwasawaIntegralSmallBallAsymptotics.lean#L133). Descriptions are in the pack.

### First-order methods

**D1:** If f: R^n -> R is convex, differentiable with L-Lipschitz continuous gradient, and attains its minimum at x*, then gradient descent with step size 1/L satisfies f(x_k) - f(x*) <= L ||x_0 - x*||^2 / (2k) for all k >= 1.

Answer: no match found.

**D2:** With step 1/L and mu-strongly convex f, ||x_k-x*||^2 <= (1-mu/L)^k ||x_0-x*||^2.

Answer: no match found.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed incorrect as written. Strong convexity alone does not imply the bound: f must also be differentiable with L-Lipschitz gradient (L >= mu > 0), x* must be the unique minimizer, and x_k must be the gradient-descent iterates x_{k+1} = x_k - (1/L) grad f(x_k). Without L-smoothness, f(x) = x^4 + (1/2)x^2 is 1-strongly convex on R yet fixed step size 1/L diverges for sufficiently large x_0.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says that f is differentiable with an L-Lipschitz gradient (L-smooth), so L is undefined. It also never says that x_k are the gradient-descent iterates x_{k+1} = x_k - (1/L)∇f(x_k), or that x* is the minimizer. With those added, the bound is true. A precise statement, proposed by a model: Let f: R^n → R be μ-strongly convex and differentiable with L-Lipschitz gradient (0 < μ ≤ L), and let x* be its unique minimizer. Then the gradient descent iterates x_{k+1} = x_k - (1/L)∇f(x_k) satisfy ||x_k - x*||^2 ≤ (1 - μ/L)^k ||x_0 - x*||^2 for all k ≥ 0.

**D3:** Nesterov's accelerated method with step 1/L satisfies f(x_k)-f* <= 2L||x_0-x*||^2/(k+1)^2 for the standard FISTA-type momentum, for all k>=1.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed incomplete as written. Omits that f: R^n -> R is convex and differentiable with L-Lipschitz gradient (L > 0), that a minimizer x* with value f* = f(x*) exists, and the exact FISTA/Nesterov momentum recurrence.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what f and L are. It omits that f must be convex and differentiable with L-Lipschitz gradient, and that a minimizer x* with value f* exists. Without these hypotheses the bound has no meaning, and it fails for nonconvex f. The iteration is also only gestured at. A precise statement, proposed by a model: Let f: R^n -> R be convex and differentiable with L-Lipschitz gradient, and let x* be a minimizer with f* = f(x*). Run the iteration x_k = y_k - (1/L)∇f(y_k), t_{k+1} = (1+sqrt(1+4t_k^2))/2, y_{k+1} = x_k + ((t_k-1)/t_{k+1})(x_k - x_{k-1}), starting from y_1 = x_0 and t_1 = 1. Then f(x_k) - f* <= 2L||x_0 - x*||^2/(k+1)^2 for all k >= 1.

- Lemmas that a proof could use (1): [`telescope`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/LeafDepthAllRecord.lean#L652). Descriptions are in the pack.

**D4:** Subgradient method with constant step R/(G sqrt(k)) satisfies min_t f(x_t)-f* <= R G/ sqrt(k).

Answer: no match found.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed imprecise as written. Omits that f is convex on R^n, that subgradients satisfy ||g_t|| <= G, that ||x_1 - x*|| <= R for a minimizer x*, and that the minimum is taken over t = 1, ..., k.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbols R, G and k are never defined, and the statement omits the hypotheses the bound needs: f convex, subgradients bounded by G (f is G-Lipschitz), and R at least the distance from x_1 to a minimizer. It also does not say that the minimum is taken over the first k iterates. A precise statement, proposed by a model: Let f be convex and G-Lipschitz on a closed convex set X (all subgradients have norm at most G), let x* be a minimizer, and let ||x_1 - x*|| <= R. Then k steps of projected subgradient descent x_{t+1} = Π_X(x_t - η g_t), with g_t ∈ ∂f(x_t) and constant step η = R/(G√k), satisfy min_{1≤t≤k} f(x_t) - f(x*) <= RG/√k, and the same bound holds for f((1/k)Σ_{t=1}^k x_t) - f(x*).

**D5:** For minimizing f(x) + g(x) where f is convex with L-Lipschitz gradient and g is closed proper convex, the proximal gradient method with step size 1/L satisfies (f(x_k) + g(x_k)) - (f(x*) + g(x*)) <= L ||x_0 - x*||^2 / (2k) for all k >= 1.

Answer: no match found.

**D6:** If f: R^n -> R has L-Lipschitz continuous gradient and satisfies the Polyak-Lojasiewicz inequality ||grad f(x)||^2 >= 2 mu (f(x) - f*), then gradient descent with step size 1/L satisfies f(x_k) - f* <= (1 - mu/L)^k (f(x_0) - f*) for all k >= 0.

Answer: no match found.

**D7:** Frank-Wolfe with step 2/(k+2) satisfies f(x_k)-f(x*) <= 2 L D^2/(k+2) for k>=0 (convex, L-smooth).

Answer: no match found.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed incorrect at k = 0. For an arbitrary feasible initial point x_0, f(x_0) - f(x*) is not controlled by L D^2 (counterexample: any non-constant linear objective f(x) = c^T x on a compact convex set has L = 0, so 2 L D^2 / 2 = 0 < f(x_0) - f(x*) whenever x_0 is not optimal). The bound holds for k >= 1 and requires specifying a compact convex domain of diameter D.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The bound cannot hold at k=0, because x_0 is an arbitrary feasible point and f(x_0)-f* is not controlled by L D^2. The statement also never says that the domain is a compact convex set or that D is its diameter. A precise statement, proposed by a model: Let f be convex and L-smooth on a compact convex set 𝒟 with diameter D, and run Frank-Wolfe from any x_0 ∈ 𝒟 with step size γ_k = 2/(k+2). Then for all k ≥ 1, f(x_k) - f(x*) ≤ 2 L D^2/(k+2); more generally 2C_f/(k+2), where C_f ≤ L D^2 is the curvature constant.

### Fenchel-young inequality

**R1:** f(x)+f*(y) >= <x,y>, with equality iff y is in the subdifferential of f at x.

Answer: no match found.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed imprecise as written. Omits that f: R^n -> (-infinity, +infinity] is proper; if f is identically +infinity, then f* is identically -infinity and f(x) + f*(y) is undefined.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what f, f* and the subdifferential are. In particular it omits that f must be a proper function on R^n and that f* is its convex conjugate. Without properness the sum f(x)+f*(y) can be the undefined expression ∞−∞; for example, if f takes the value −∞ somewhere, then f* is identically +∞. A precise statement, proposed by a model: Let f: R^n → (−∞,+∞] be proper and let f*(y) = sup_z { <z,y> − f(z) } be its convex conjugate. Then f(x) + f*(y) ≥ <x,y> for all x, y (Fenchel–Young). Equality holds if and only if y ∈ ∂f(x), where ∂f(x) = { y : f(z) ≥ f(x) + <y, z−x> for all z }.

### Proximal operator

**R2:** The prox of a closed proper convex function is single-valued and firmly nonexpansive.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_min_norm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KFiniteVectorsDense.lean#L25). Descriptions are in the pack.

### Descent lemma

**R3:** If grad f is L-Lipschitz then f(y) <= f(x)+grad f(x)^T(y-x)+(L/2)||y-x||^2.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Incorrect as written (flagged by only one model, so not previously noted on this page). Requires the domain of f to contain the line segment [x, y] (for example, f: R^n -> R or an open convex domain). Counterexample on a disconnected domain: f(x) = 0 on (-infinity, 0) and f(x) = 10 on (1, +infinity) has grad f = 0 everywhere (L = 0), yet f(2) = 10 > f(-1) + 0 + 0 = 0.

- Lemmas that a proof could use (3): [`norm_taylor_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSmoothCuspFormFrechetModerateGrowthRepStatement.lean#L363), [`taylor_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PChartTaylorCover.lean#L46), [`taylor_two`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/LieGeometryGrowth/StepEx.lean#L372). Descriptions are in the pack.

### Lower complexity bound

**R4:** No first-order method can beat the O(1/k^2) rate on smooth convex problems.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not define the function class (convex with L-Lipschitz gradient), the method class (black-box methods with x_k ∈ x_0 + span of past gradients), the error measure, or the fact that this is a worst-case bound. It also omits the requirement that the dimension be large relative to k; in fixed dimension n, cutting-plane methods converge linearly and eventually beat 1/k^2. A precise statement, proposed by a model: For any L>0, x_0, and 1 ≤ k ≤ (n−1)/2, there is a convex function f on R^n with L-Lipschitz gradient such that every first-order method generating x_k ∈ x_0 + span{∇f(x_0),…,∇f(x_{k−1})} satisfies f(x_k) − f* ≥ 3L‖x_0 − x*‖²/(32(k+1)²). Hence, uniformly over dimensions, no such method has a worst-case rate better than O(L‖x_0−x*‖²/k²), and Nesterov's accelerated gradient method attains this rate. Not yet confirmed by a person of the field.

### Second-order conditions

**R5:** A twice differentiable f is convex iff its Hessian is PSD everywhere.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Junhao Chen, 2026-12-28): Confirmed incorrect as written. Requires dom f to be open and convex; on a disconnected open domain such as (-infinity, 0) union (1, +infinity), a locally constant function has zero (hence PSD) Hessian everywhere yet is not convex.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement leaves out the condition on the domain. The second-order condition characterizes convexity only when dom f is open and convex. Under Boyd & Vandenberghe's definition, a function on a non-convex domain is not convex, even if its Hessian is PSD everywhere. A precise statement, proposed by a model: Let f be twice differentiable with open domain dom f. Then f is convex if and only if dom f is convex and ∇²f(x) ⪰ 0 for all x in dom f.

- Lemmas that a proof could use (5): [`ctw_swap`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/ClassicalToWeakSolution.lean#L45), [`deriv_deriv_nonneg_of_isLocalMin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Intersections/RegularizedCurvature.lean#L76), [`fderiv2_eq_deriv2`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/AnalyticForms/PlurisubharmonicFunctions/PshRegMax.lean#L219), [`sndDeriv_nonneg_of_isLocalMin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Intersections/RegularizedCurvature.lean#L114) and 1 more. Descriptions are in the pack.
