# What the proof holds for control theory and dynamical systems

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 1. For 17 it holds only general lemmas, and for 12 no match was found. On its route, the proof relies on 0 published results that the field uses itself and 1 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 1 | 3 |
| only a lemma that a proof of it could use | 17 | 22 |
| no match found | 12 | 5 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Linear systems | 5 | 0 | 0 | 5 | 0 |
| Stability and lyapunov methods | 6 | 0 | 0 | 4 | 2 |
| Nonlinear dynamical systems | 5 | 0 | 0 | 1 | 4 |
| Ergodic theory | 5 | 0 | 1 | 2 | 2 |
| Optimal and robust control | 4 | 0 | 0 | 3 | 1 |
| Kalman decomposition | 1 | 0 | 0 | 1 | 0 |
| Lyapunov converse theorem | 1 | 0 | 0 | 1 | 0 |
| Birkhoff recurrence | 1 | 0 | 0 | 0 | 1 |
| Variational principle | 1 | 0 | 0 | 0 | 1 |
| Hartman-grobman and poincare maps | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/control.needs.json` and `packs/control.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. One person of the field (Junzhe Shi) has read this page and left 5 notes, printed under the items they concern. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+control%3A+); the form asks for the same three things.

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

About objects the field works with, named by both models:

- **Proved in the proof:** [Radford's shuffle polynomial theorem for shuffle algebras](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/RadfordShufflePolynomialHolds.lean#L675) (Radford). Shuffle algebra structure underlies Chen-Fliess series and Lie-series expansions of nonlinear control systems, where iterated integrals are organized by shuffle products. In the proof: a theorem of the proof has exactly this statement; its statement needs 13 definitions of the proof.

One of the two models named 18 more; they are in `packs/control.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| D4 | [`haarP`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/InductionEstimates/IwahoriHeckeInjectivity/IdempotentTraces/TypeOf.lean#L72) | special case | a stronger model, against the Lean statement | in the base library: follows in a few lines from `MeasureTheory.Measure.haarMeasure_self` (a proof compiled) | yes |

## Every fact on the list

### Linear systems

**A1:** A continuous-time linear time-invariant system dx/dt = A x + B u with A in R^(n x n) and B in R^(n x m) is controllable if and only if the controllability matrix [B, A B, ..., A^(n-1) B] has rank n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`finrank_ker_mulVecLin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/IndefiniteReal/FinitePlaces/ExistsSmulOfMapResidueEqZero.lean#L130), [`linearIndependent_col_of_rank`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ConstTermEqZeroOfFrame.lean#L187), [`mem_cols`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/FrameEstimates/CuspRapid.lean#L192), [`rank_fromCols_eq_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CompactnessStatement.lean#L233) and 2 more. Descriptions are in the pack.

**A2:** A continuous-time linear time-invariant system dx/dt = A x, y = C x with A in R^(n x n) and C in R^(p x n) is observable if and only if the observability matrix [C; C A; ...; C A^(n-1)] has rank n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`finrank_ker_mulVecLin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/IndefiniteReal/FinitePlaces/ExistsSmulOfMapResidueEqZero.lean#L130), [`finrank_leftKer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CompactnessStatement.lean#L259), [`mem_ker_mulVecLin_of`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CuspFormEvaluations/ExistsShortHarmonicFamilyUnimodular.lean#L142), [`nontrivial_ker_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AbelianSchemeLawProofs/ExistsKerIffMinors.lean#L46) and 1 more. Descriptions are in the pack.

**A3:** A pair (A, B) with A in R^(n x n) and B in R^(n x m) is controllable if and only if the matrix [lambda I - A, B] has rank n for every complex eigenvalue lambda of A.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`finrank_ker_mulVecLin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/IndefiniteReal/FinitePlaces/ExistsSmulOfMapResidueEqZero.lean#L130), [`rank_fromCols_eq_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CompactnessStatement.lean#L233). Descriptions are in the pack.

**A4:** If (A, B) is a controllable pair with A in R^(n x n) and B in R^(n x m), then for any monic polynomial p(s) of degree n with real coefficients, there exists a real state-feedback matrix K in R^(m x n) such that the characteristic polynomial of A - B K is p(s).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_charpoly_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/KappaConstantMulOfCoprimeEllipticPolynomials.lean#L364). Descriptions are in the pack.

**A5:** For A in R^(n x n), B in R^(n x m), and locally integrable u, the unique solution to dx/dt = A x(t) + B u(t) with x(0) = x0 is x(t) = exp(A t) x0 + integral_0^t exp(A (t - s)) B u(s) ds.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`exp_eq_of_hasDerivAt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/ArchimedeanWhittaker/FiltrationCocycleLiftCriterion.lean#L66), [`flow`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/WeakExponentialActionOnFockVectors.lean#L40), [`hasDerivAt_expm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/TensorRepresentations/UnitarizeC.lean#L181). Descriptions are in the pack.

### Stability and lyapunov methods

**B1:** If x = 0 is an equilibrium of dx/dt = f(x) with f locally Lipschitz on a neighborhood D of 0, and there exists a continuously differentiable function V: D -> R such that V(0) = 0, V(x) > 0 for x != 0, and grad V(x) . f(x) < 0 for all x in D without {0}, then x = 0 is asymptotically stable.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_lipschitz_near`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Regularisation/PTruncTransfer.lean#L23). Descriptions are in the pack.

**B2:** If Omega is compact and positively invariant, V is C^1 with dV/dt <= 0 on Omega, then every solution starting in Omega approaches the largest invariant set contained in {x in Omega : grad V(x).f(x)=0} (LaSalle invariance principle).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what f is. The underlying system, an autonomous ODE x' = f(x) with f locally Lipschitz on a domain D containing Omega, is left implicit, along with the domain of V. Autonomy matters: the principle fails in general for time-varying systems. A precise statement, proposed by a model: Let f: D -> R^n be locally Lipschitz on a domain D ⊂ R^n, and let Omega ⊂ D be compact and positively invariant for x' = f(x). Let V: D -> R be C^1 with Vdot(x) = grad V(x)·f(x) <= 0 on Omega, let E = {x in Omega : Vdot(x) = 0}, and let M be the largest invariant set in E. Then every solution starting in Omega approaches M as t -> infinity. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`exists_lip_near`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/GlobalRegularizationStatementHolds.lean#L188), [`exists_lipschitz_near`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Regularisation/PTruncTransfer.lean#L23). Descriptions are in the pack.

**B3:** If x = 0 is an equilibrium of dx/dt = f(x) with f continuously differentiable, and all eigenvalues of the Jacobian Df(0) have strictly negative real parts, then x = 0 is exponentially stable; if at least one eigenvalue has strictly positive real part, then x = 0 is unstable.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`vmstab_hasDerivAt_entry`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LowerKTypesPTensorStableUnderK.lean#L132). Descriptions are in the pack.

**B4:** A real n x n matrix A is Hurwitz iff for some (equivalently every) symmetric positive definite Q there exists a unique symmetric positive definite P solving A^T P + P A = -Q.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`posDef_of`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/UnitaryActHalfSpace.lean#L98), [`posdef_iff_re`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/SiegelWeilProof/HolomorphicContinuation/CayleyCosetSums/ContinuousQuad.lean#L33). Descriptions are in the pack.

**B5:** If u and beta are continuous real-valued functions on [a, b] with beta >= 0 and u(t) <= alpha + integral_a^t beta(s) u(s) ds for all t in [a, b] and some constant alpha, then u(t) <= alpha exp(integral_a^t beta(s) ds) for all t in [a, b].

Answer: no match found.

**B6:** If a differentiable function f: [0, infinity) -> R has a finite limit as t -> infinity and its derivative f' is uniformly continuous on [0, infinity), then f'(t) -> 0 as t -> infinity.

Answer: no match found.

### Nonlinear dynamical systems

**C1:** If x0 is a hyperbolic equilibrium point of a C^1 vector field f on R^n (no eigenvalue of Df(x0) has zero real part), then there exists a homeomorphism on a neighborhood of x0 that conjugates the flow of dx/dt = f(x) to the flow of its linearization dy/dt = Df(x0) y.

Answer: no match found.

**C2:** If x0 is a hyperbolic equilibrium of a C^k (k >= 1) vector field f on R^n, then the local stable and unstable sets of x0 are C^k embedded submanifolds tangent at x0 to the stable and unstable eigenspaces of Df(x0), respectively.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`loc_glue`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/PolarMapContDiffAtBase.lean#L379). Descriptions are in the pack.

**C3:** If a forward orbit of a C^1 planar vector field lies in a compact set K containing only finitely many equilibria and its omega-limit set contains no equilibria, then the omega-limit set is a periodic orbit (Poincare-Bendixson).

Answer: no match found.

**C4:** If f: D -> R^2 is a C^1 vector field on a simply connected domain D in R^2 and the divergence div(f) is not identically zero and does not change sign on D, then dx/dt = f(x) has no closed orbits contained in D.

Answer: no match found.

Note from a reviewer of the field (Junzhe Shi, 2026-12-10): False as written. A counterexample: a planar field whose divergence is zero on a disc that holds a circular periodic orbit and positive elsewhere satisfies the sentence and has a periodic orbit. The standard sufficient condition is stricter, for example that the divergence keeps one strict sign on the region, or that it is not identically zero on any non-empty open subset. A formal proof of a weakened or altered statement would not prove the result of control theory that was meant.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Requiring only that div f is not identically zero on all of D is too weak. The divergence can vanish on a whole region bounded by a closed orbit and be nonzero elsewhere in D, and Green's theorem then gives no contradiction. A precise statement, proposed by a model: Let f be C^1 on a simply connected domain D in R^2. If div f does not change sign on D and does not vanish identically on any open subset of D, then dx/dt = f(x) has no closed orbit lying entirely in D. Equivalently, it suffices that div f is not identically zero on the region enclosed by any candidate closed orbit. Not yet confirmed by a person of the field.

**C5:** If f is C^k (k >= 1) with equilibrium 0, then there exists a C^k local center manifold tangent at 0 to the center eigenspace of Df(0); it need not be unique.

Answer: no match found.

### Ergodic theory

**D1:** Let (X, B, mu) be a probability space and T: X -> X a measure-preserving transformation; then for any measurable set A with mu(A) > 0, almost every point x in A returns to A infinitely often under iteration of T.

Answer: no match found.

**D2:** Let (X, B, mu) be a probability space, T: X -> X a measure-preserving transformation, and f in L^1(mu); then (1/n) sum_{k=0}^{n-1} f(T^k x) converges for mu-almost every x to a T-invariant L^1 function f*, and if T is ergodic, f* equals integral f dmu almost everywhere.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`fatou_real`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/MixedIntegralTendstoOffDivisor.lean#L303), [`integral_comp_mp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/PieriRules/ThetaBesselIsometries/GapCoefficientDerivativeBound.lean#L169), [`integral_comp_mp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilFormulaRootExchangeParabolicIntersection.lean#L25), [`setIntegral_comp_of_stable`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/LevelThetaSpan.lean#L902). Descriptions are in the pack.

**D3:** Let H be a Hilbert space and U: H -> H a unitary operator; then for every f in H, the averages (1/n) sum_{k=0}^{n-1} U^k f converge in the norm of H to the orthogonal projection of f onto the subspace of U-invariant vectors.

Answer: no match found.

**D4:** Every continuous map T: X -> X on a non-empty compact metrizable space X admits at least one T-invariant Borel probability measure.

Answer: a special case.

- [`haarP`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/InductionEstimates/IwahoriHeckeInjectivity/IdempotentTraces/TypeOf.lean#L72) (a special case; a stronger model, against the Lean statement; in the base library: follows in a few lines from `MeasureTheory.Measure.haarMeasure_self` (a proof compiled)): For any compact topological group B equipped with its Borel sigma-algebra, there exists a probability measure on B that is invariant under left multiplication by every element of B. In other words, B admits a left Haar probability measure.

**D5:** For an ergodic system and finite partition P with finite entropy H(P), -(1/n) log mu(P_n(x)) converges a.e. and in L^1 to h(T,P) (Shannon-McMillan-Breiman).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`integrable_of_tendsto_of_integral_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/PLemmaETruncMass.lean#L169). Descriptions are in the pack.

### Optimal and robust control

**E1:** If u*(t) minimizes integral_0^T L(x(t), u(t)) dt + phi(x(T)) subject to dx/dt = f(x, u) with x(0) = x0, then there exists an absolutely continuous costate p(t) such that u*(t) maximizes H(x*(t), u, p(t)) = p(t) . f(x*(t), u) - L(x*(t), u) over admissible u for almost every t in [0, T], with dp/dt = -dH/dx and p(T) = -grad phi(x*(T)).

Answer: no match found.

Note from a reviewer of the field (Junzhe Shi, 2026-12-10): Incomplete. The Pontryagin maximum principle is stated without its regularity and normality conditions.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The conclusion is the right free-endpoint Pontryagin maximum principle, and the normal form with these sign conventions is valid. But the statement never states the regularity it needs: f and L continuous with continuous partial derivatives in x, phi C^1, and measurable bounded controls taking values in a control set U. It also leaves x* and 'admissible u' undefined. A precise statement, proposed by a model: Let f and L be continuous on R^n x U, with continuous partial derivatives in x, and let phi be C^1. Suppose a measurable, essentially bounded control u*: [0,T] -> U, with corresponding trajectory x* solving dx/dt = f(x,u), x(0) = x0, minimizes the cost integral_0^T L(x,u) dt + phi(x(T)) over all such controls, with T fixed and x(T) free. Then there is an absolutely continuous p with dp/dt = -H_x(x*, u*, p) and p(T) = -grad phi(x*(T)) such that, for a.e. t, u*(t) maximizes H(x*(t), u, p(t)) = p(t)·f(x*(t), u) - L(x*(t), u) over u in U. Not yet confirmed by a person of the field.

**E2:** For a stabilizable and detectable linear system dx/dt = A x + B u, y = C x with R > 0, the infinite-horizon cost integral_0^infinity (x^T C^T C x + u^T R u) dt is minimized by u = -R^(-1) B^T P x, where P is the unique symmetric positive semidefinite solution to A^T P + P A - P B R^(-1) B^T P + C^T C = 0.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`posSemidef_of_real`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/MatrixCharts/BoundsY.lean#L31). Descriptions are in the pack.

**E3:** The closed loop with unity negative feedback is stable iff the Nyquist plot of G(j omega) encircles -1 exactly P times counterclockwise (and does not pass through -1).

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Junzhe Shi, 2026-12-10): Incomplete. In the Nyquist criterion, P is not defined, and the conditions on the contour and on the poles are not stated.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbol P is never defined; it must be the number of right-half-plane poles of the open-loop transfer function G. The statement also leaves out the standing assumptions: G is a proper rational loop transfer function with no unstable pole-zero cancellations, and the Nyquist contour is indented around any poles of G on the imaginary axis. A precise statement, proposed by a model: Let G(s) be a proper rational loop transfer function with P poles in the open right half-plane and no unstable pole-zero cancellations. Take the Nyquist contour indented around any poles of G on the imaginary axis, and suppose the Nyquist plot of G does not pass through -1. Then the unity negative feedback closed loop is stable iff the Nyquist plot encircles -1 exactly P times counterclockwise (in general, the number of unstable closed-loop poles is Z = N + P, where N is the number of clockwise encirclements of -1). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`circle_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/RegularisedSiegelWeil/ThetaIdempotents/SphBound.lean#L526). Descriptions are in the pack.

**E4:** If two input-output stable systems H1 and H2 with finite L2-gains gamma1 and gamma2 are connected in a feedback loop and gamma1 * gamma2 < 1, then the closed-loop system is input-output L2-stable.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement omits the well-posedness hypothesis of the small-gain theorem: the feedback interconnection must have unique solutions in the extended space for every pair of external inputs. Without that, the 'closed-loop system' is not well defined, and a finite (non-incremental) gain with loop gain below one does not by itself ensure that solutions exist or are unique. A precise statement, proposed by a model: Let H1, H2: L2e -> L2e be finite-gain L2-stable, with ||(H_i e_i)_tau|| <= gamma_i ||(e_i)_tau|| + beta_i for all tau. Suppose the feedback connection e1 = u1 - H2 e2, e2 = u2 + H1 e1 is well-posed, meaning that for every pair of inputs (u1, u2) in L2e it has unique solutions (e1, e2, y1, y2) in L2e. If gamma1*gamma2 < 1, then the closed-loop map from (u1, u2) to (e1, e2) (equivalently to (y1, y2)) is finite-gain L2-stable. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`eLpNorm_two_le_ofReal_sqrt_of_integral_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/LevelZeroPairingEqIntegralInnerTopVectors.lean#L176). Descriptions are in the pack.

### Kalman decomposition

**R1:** Any LTI system can be transformed by similarity into controllable/uncontrollable and observable/unobservable parts; the transfer function depends only on the controllable and observable part.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The claim is the Kalman decomposition and is true in spirit, but it is too vague to check. It does not say the system is finite-dimensional, what form the transformed system takes (a block-triangular structure, not a decoupled sum of four parts), or that the feedthrough D also enters the transfer function. A precise statement, proposed by a model: For a finite-dimensional LTI system (A,B,C,D), there is an invertible T such that (T^{-1}AT, T^{-1}B, CT) has the Kalman block form. The state splits as x = (x_co, x_cō, x_c̄o, x_c̄ō); A is block upper-triangular with the appropriate zero blocks; B = (B_co, B_cō, 0, 0) and C = (C_co, 0, C_c̄o, 0). The pair (A_co, B_co) is controllable and (C_co, A_co) is observable, and the transfer function satisfies C(sI−A)^{-1}B + D = C_co(sI−A_co)^{-1}B_co + D. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`conj_inv_mul_conj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/LaplaceOperators/LaplaceEstimates/CayleyConjInvMemHermitianGroup.lean#L22), [`exists_conj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/LengthHeckeQuotientLeCocycleSpanDeterminant.lean#L214). Descriptions are in the pack.

### Lyapunov converse theorem

**R2:** If the origin is exponentially stable for a C^1 system, then a Lyapunov function V exists with quadratic-type bounds and negative-definite derivative.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is true in spirit but too vague to check. "Quadratic-type bounds" and "negative-definite derivative" are not specified, and it does not say on what domain V exists. It also omits the hypothesis Khalil uses for time-varying systems: a bounded Jacobian, uniformly in t, on a ball around the origin. A precise statement, proposed by a model: Let x = 0 be an exponentially stable equilibrium of dx/dt = f(t,x). Here f is continuously differentiable on [0,∞) × D, with D = {‖x‖ < r}, and the Jacobian ∂f/∂x is bounded on D uniformly in t; for an autonomous C^1 system this bound holds automatically on a smaller ball. Then there exist a C^1 function V(t,x) and constants c1, c2, c3, c4 > 0 such that, on some ball D0 ⊂ D, c1‖x‖² ≤ V ≤ c2‖x‖², ∂V/∂t + (∂V/∂x) f ≤ −c3‖x‖², and ‖∂V/∂x‖ ≤ c4‖x‖ (Khalil, Thm. 4.14). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`quadForm_eventually_unif_negDef`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilOneParamMovesFockVacuumSmoothlyStatement.lean#L706), [`quadForm_unif_target`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilOneParamMovesFockVacuumSmoothlyStatement.lean#L757), [`quad_lower_core`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Regularisation/Assembly.lean#L772). Descriptions are in the pack.

### Birkhoff recurrence

**R3:** Every continuous map of a compact metric space has a minimal set; unique ergodicity implies uniform convergence of ergodic averages for continuous functions.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement joins two unrelated theorems: the existence of minimal sets, and Oxtoby's uniform convergence under unique ergodicity. It also does not say what the averages converge to, which is the integral of f against the unique invariant measure. A precise statement, proposed by a model: (1) Every continuous map T of a nonempty compact metric space X has a minimal set, that is, a nonempty closed T-invariant set with no proper nonempty closed invariant subset. (2) Separately, if T: X → X is continuous on a compact metric space and uniquely ergodic with invariant probability measure μ, then for every continuous f: X → ℝ, (1/n)∑_{i=0}^{n-1} f(T^i x) → ∫ f dμ uniformly in x ∈ X. Not yet confirmed by a person of the field.

### Variational principle

**R4:** For a continuous map on a compact metric space, topological entropy equals the supremum of measure-theoretic entropies over invariant probability measures.

Answer: no match found.

### Hartman-grobman and poincare maps

**R5:** Periodic orbit stability is determined by the Floquet multipliers, the eigenvalues of the Poincare map derivative.

Answer: no match found.

Note from a reviewer of the field (Junzhe Shi, 2026-12-10): Imprecise. The sentence does not separate the cases of Floquet multipliers inside, outside and on the unit circle.

Note on the sentence above: two stronger models that checked it find it imprecise as written. "Stability is determined by" is too vague to check, and as a literal claim it holds only in the hyperbolic case: if some multiplier lies on the unit circle, linearization does not decide stability. It also blurs the n Floquet multipliers of the monodromy matrix, which include a trivial multiplier 1 along the flow, with the n−1 eigenvalues of the Poincaré map derivative. A precise statement, proposed by a model: Let γ be a periodic orbit of a C^1 autonomous vector field on R^n, and let P be a Poincaré map on a transverse section at a point of γ. The eigenvalues of DP are the n−1 nontrivial Floquet multipliers, i.e. the monodromy-matrix eigenvalues other than the trivial multiplier 1. If all of them have modulus less than 1, γ is asymptotically (orbitally) stable; if at least one has modulus greater than 1, γ is unstable; if none exceeds 1 in modulus but some has modulus exactly 1, the linearization does not determine stability. Not yet confirmed by a person of the field.
