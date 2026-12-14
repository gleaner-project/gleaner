# What the proof holds for economics and game theory

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 3. For 14 it holds only general lemmas, and for 13 no match was found. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 3 | 4 |
| only a lemma that a proof of it could use | 14 | 20 |
| no match found | 13 | 6 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Fixed points | 5 | 0 | 2 | 2 | 1 |
| Equilibrium existence | 5 | 0 | 0 | 2 | 3 |
| Convexity and separation | 5 | 0 | 1 | 4 | 0 |
| Social choice | 5 | 0 | 0 | 3 | 2 |
| Mechanism design | 5 | 0 | 0 | 1 | 4 |
| Revelation of types | 1 | 0 | 0 | 0 | 1 |
| Existence of correlated equilibrium | 1 | 0 | 0 | 0 | 1 |
| Minimax theorem | 1 | 0 | 0 | 1 | 0 |
| Supermodular games | 1 | 0 | 0 | 0 | 1 |
| Existence with incomplete information | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/economics.needs.json` and `packs/economics.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+economics%3A+); the form asks for the same three things.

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

One of the two models named 1 more; they are in `packs/economics.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| A1 | [`exists_fixed`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/ContractI.lean#L98) | special case | both models | not found in the base library by the checks | no |
| A3 | [`existsUnique_fixedPoint`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/ThetaMetrics/EqZeroOrSingleOfDegreeLtTwo.lean#L245) | special case | both models | not found in the base library by the checks | no |
| A3 | [`exists_fixed`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/ContractI.lean#L98) | special case | both models | not found in the base library by the checks | no |
| A3 | [`fixB`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/RegularSemisimpleFibres/FrobeniusLocalPairs/StrictNear.lean#L25) | special case | both models | not found in the base library by the checks | yes |
| A3 | [`fix_ex`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/OpenNear.lean#L52) | special case | both models | not found in the base library by the checks | no |
| A3 | [`frobpin_geom`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/FrobPiNPf.lean#L38) | special case | both models | not found in the base library by the checks | no |
| A3 | [`sub_id_bij_of_contracting`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SubIdBijOfContracting.lean#L19) | special case | both models | not found in the base library by the checks | yes |
| C1 | [`exists_between_finset`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/LinkedUnramifiedChains/ScalarIrreducibility/RedAbs.lean#L174) | special case | both models | not found in the base library by the checks | yes |

## Every fact on the list

### Fixed points

**A1:** Brouwer fixed-point theorem: Every continuous function from a nonempty compact convex subset of Euclidean space to itself has at least one fixed point.

Answer: a special case.

- [`exists_fixed`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/ContractI.lean#L98) (a special case; judged by both models; not found in the base library by the checks): Let E be a valued field, let e be a point of E^n, and let r and ρ be elements of its value group with ρ < 1. Suppose F maps E^n to itself, sends every point of the closed polydisc of radius r about e into that polydisc, and is a contraction with factor ρ on it, meaning that for points x, y in the polydisc, the coordinatewise distance of F x and F y is bounded by ρ times the distance of x and y. Then F has a fixed point x in that polydisc.

**A2:** Kakutani fixed-point theorem: Every upper hemicontinuous correspondence from a nonempty compact convex subset of Euclidean space to itself with nonempty closed convex values has at least one fixed point.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181), [`isCompact_setOf_val`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IntegralQuotientEqIntegralFactorQuotient.lean#L134). Descriptions are in the pack.

**A3:** Banach fixed-point theorem: Every contraction mapping on a nonempty complete metric space has a unique fixed point.

Answer: a special case.

- [`existsUnique_fixedPoint`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/ThetaMetrics/EqZeroOrSingleOfDegreeLtTwo.lean#L245) (a special case; judged by both models; not found in the base library by the checks): Let σ and τ be index types and S a commutative ring, and let Φ map families of formal power series in τ over S, indexed by σ, to families of the same kind. Suppose Φ sends families with zero constant terms to families with zero constant terms, and that whenever two such families agree to order at least k, their images under Φ agree to order at least k+1. Then there is exactly one family of series with zero constant terms that is fixed by Φ.
- [`exists_fixed`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/ContractI.lean#L98) (a special case; judged by both models; not found in the base library by the checks): Let E be a valued field, let e be a point of E^n, and let r and ρ be elements of its value group with ρ < 1. Suppose F maps E^n to itself, sends every point of the closed polydisc of radius r about e into that polydisc, and is a contraction with factor ρ on it, meaning that for points x, y in the polydisc, the coordinatewise distance of F x and F y is bounded by ρ times the distance of x and y. Then F has a fixed point x in that polydisc.
- [`fixB`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/RegularSemisimpleFibres/FrobeniusLocalPairs/StrictNear.lean#L25) (a special case; judged by both models; not found in the base library by the checks): Let ι be a finite index set, and let E be a valued field with a value-like ordering, with r and c elements of the value group, c < 1. Suppose F maps tuples indexed by ι to tuples, such that whenever all components of a tuple have valuation at most r, each component of F of that tuple also has valuation at most r, and F is a contraction by factor c in the valuation sense on such bounded tuples. Then there exists a tuple u, all of whose components have valuation at most r, that is a fixed point of F.
- [`fix_ex`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/OpenNear.lean#L52) (a special case; judged by both models; not found in the base library by the checks): Let f be a self-map of the space of matrices (indexed by two finite types) with entries in a valued field E, and let c and R be elements of the value group with c < 1. Suppose f maps every matrix whose entries have valuation at most R to such a matrix, and f is a contraction by factor c in the valuation metric on that set; then f has a fixed point among matrices with all entries of valuation at most R.
- [`frobpin_geom`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/FrobPiNPf.lean#L38) (a special case; judged by both models; not found in the base library by the checks): Let A be a commutative ring, I an ideal of A such that M is I-adically complete, and f an additive endomorphism of M that maps each power I^k M into I^(k+1) M. Then for every element b of M there is exactly one element y of M with f(y) − y = b.
- [`sub_id_bij_of_contracting`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SubIdBijOfContracting.lean#L19) (a special case; judged by both models; not found in the base library by the checks): Let A be a commutative ring, M an A-module, and I an ideal of A, with M precomplete and Hausdorff with respect to I. If T is an additive endomorphism of M that maps each power I^j M into I^(j+1) M, then every element b of M equals T(m) − m for some m in M, and the only fixed point of T is 0.

**A4:** Tarski fixed-point theorem: Every order-preserving function on a nonempty complete lattice has a nonempty complete lattice of fixed points, and in particular a least and a greatest fixed point.

Answer: no match found.

**A5:** Berge maximum theorem: If a continuous real-valued function is maximized over a compact-valued continuous correspondence, then the maximum value function is continuous and the argmax correspondence is upper hemicontinuous and compact-valued.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement omits the standard hypothesis that the constraint correspondence is nonempty-valued. Without it, the maximum value function is undefined wherever the feasible set is empty. A precise statement, proposed by a model: Let X and Θ be topological spaces, let f: X×Θ→ℝ be continuous, and let C: Θ⇉X be a continuous (upper and lower hemicontinuous) correspondence with nonempty compact values. Then the value function v(θ)=max_{x∈C(θ)} f(x,θ) is continuous, and the argmax correspondence θ↦{x∈C(θ): f(x,θ)=v(θ)} is nonempty-valued, compact-valued and upper hemicontinuous. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (5): [`closed_exists_of_compact`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/CompactCellConvergence/ClosedExistsOfCompact.lean#L181), [`continuous_iSup_fin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/ThetaCellCovers/KernelDiagonalIntegrableHolds.lean#L47), [`exists_bounds`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ChamberPairThreeFour.lean#L116), [`fold_continuousOn`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/ContinuousOnMajorantFlagLengths.lean#L87) and 1 more. Descriptions are in the pack.

### Equilibrium existence

**B1:** Nash's theorem: Every finite normal-form game has at least one mixed-strategy Nash equilibrium.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`simplex_compact`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/PermutationSigns/SimplexCompact.lean#L168). Descriptions are in the pack.

**B2:** Glicksberg (with Fan): a normal-form game with nonempty compact convex strategy spaces in a locally convex Hausdorff space and continuous, quasi-concave payoffs has a pure-strategy Nash equilibrium. Glicksberg's own theorem: compact metric strategy spaces with continuous payoffs have a mixed-strategy equilibrium.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement bundles two distinct theorems: the Debreu–Glicksberg–Fan pure-strategy existence theorem and Glicksberg's mixed-strategy existence theorem. It also leaves open key hypotheses: whether the number of players is finite, and that quasi-concavity is required only in each player's own strategy. A precise statement, proposed by a model: (Debreu–Glicksberg–Fan) In a game with finitely many players, suppose each strategy set is a nonempty compact convex subset of a locally convex Hausdorff topological vector space, and each payoff is continuous on the product of the strategy sets and quasi-concave in the player's own strategy. Then the game has a pure-strategy Nash equilibrium. Separately (Glicksberg): a game with finitely many players, compact metric (indeed compact Hausdorff) strategy spaces and continuous payoffs has a Nash equilibrium in mixed strategies, that is, in Borel probability measures on the strategy spaces. Not yet confirmed by a person of the field.

**B3:** Arrow-Debreu: with continuous, convex, locally nonsatiated preferences, endowments in the interior of the consumption set, and closed convex production sets that allow inaction and are irreversible, a Walrasian equilibrium exists.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement omits the no-free-production condition (aggregate Y ∩ R^L_+ ⊆ {0}), or equivalently any condition that keeps the attainable set bounded. Without it, firms can produce goods from nothing, and existence fails even though every listed hypothesis holds. A precise statement, proposed by a model: Consider a private-ownership economy where each consumption set X_i is closed, convex and bounded below (e.g., R^L_+), and each preference is continuous, convex and locally nonsatiated with ω_i in the interior of X_i. Suppose each Y_j is closed and convex with 0 ∈ Y_j, and aggregate Y = ΣY_j satisfies free disposal (−R^L_+ ⊆ Y), irreversibility (Y ∩ (−Y) = {0}) and no free production (Y ∩ R^L_+ ⊆ {0}). Then a Walrasian equilibrium exists. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**B4:** Debreu-Mantel-Sonnenschein: any continuous function on the price simplex that is homogeneous of degree zero, satisfies Walras's law, and is bounded below, coincides on any compact subset of the strictly positive prices with the aggregate excess demand of some exchange economy with as many consumers as goods.

Answer: no match found.

**B5:** Gale-Shapley stable matching theorem: In every two-sided one-to-one matching market with strict preferences, the set of stable matchings is nonempty.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement leaves out the hypothesis that the market is finite. With infinitely many agents, strict preferences need not have a most-preferred element, and a stable matching can fail to exist. A precise statement, proposed by a model: In every two-sided one-to-one matching market with finitely many men and finitely many women, where each agent has strict preferences over the agents on the other side and remaining unmatched, the set of stable matchings is nonempty. For example, the deferred-acceptance algorithm produces a stable matching. Not yet confirmed by a person of the field.

### Convexity and separation

**C1:** Hyperplane separation theorem: Two disjoint nonempty convex subsets of Euclidean space can be separated by a hyperplane; if one is compact and the other is closed, they can be strictly separated.

Answer: a special case.

- [`exists_between_finset`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/LinkedUnramifiedChains/ScalarIrreducibility/RedAbs.lean#L174) (a special case; judged by both models; not found in the base library by the checks): Let L and U be finite sets of real numbers such that every element of L is strictly less than every element of U. Then there exist real numbers α and β with α < β such that every element of L is at most α and every element of U is at least β.
- Lemmas that a proof could use (2): [`UpperTheory.V.ConeExtensionAcyclic.nerve_sep`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ConvexNerveComplexes/AcycSimp.lean#L418), [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**C2:** Farkas' lemma: For a real matrix A and vector b, either there exists a nonnegative vector x such that Ax = b, or there exists a vector y such that y^T A >= 0 and y^T b < 0, but not both.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`basic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UnramifiedDepth/DropLevelsBasic.lean#L128), [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313), [`fm_scalarR`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L55). Descriptions are in the pack.

**C3:** Karush-Kuhn-Tucker theorem: If a differentiable objective function and differentiable inequality constraints satisfy a constraint qualification at a local maximum, then there exist nonnegative multipliers satisfying complementary slackness and stationarity of the Lagrangian; if the objective is concave and the constraints are convex, these conditions are sufficient for a global maximum.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never gives the form of the constraints (g_i(x) ≤ 0 or g_i(x) ≥ 0), so 'convex constraints' and the sign of the multipliers are ambiguous. The sufficiency claim also leaves out primal feasibility of the candidate point: an unconstrained maximizer outside the feasible set, with all multipliers zero, satisfies stationarity and complementary slackness without being a constrained maximum. A precise statement, proposed by a model: Consider max f(x) subject to g_i(x) ≤ 0, i=1,…,m, with f and g_i differentiable. If x* is a local maximum at which a constraint qualification holds, then there exist λ_i ≥ 0 with ∇f(x*) = Σ λ_i ∇g_i(x*) and λ_i g_i(x*) = 0 for all i. Conversely, if f is concave, each g_i is convex, and a feasible x* satisfies these conditions for some λ ≥ 0, then x* is a global maximum. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**C4:** Envelope theorem: if the value function is differentiable at the parameter (e.g. under Milgrom-Segal conditions), its derivative equals the partial derivative of the Lagrangian with respect to the parameter, evaluated at an optimal solution and its multipliers.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Differentiability of the value function does not guarantee that Lagrange multipliers exist at the optimum, so the formula can be meaningless. Without a constraint qualification, multipliers can also fail to be unique. The cited Milgrom-Segal conditions concern a choice set that does not depend on the parameter; they say nothing about multipliers for parameter-dependent constraints. A precise statement, proposed by a model: Let V(a) = max_x f(x,a) subject to g_k(x,a) ≥ 0 (or = 0), with f and g continuously differentiable. Suppose x*(a) is an optimal solution at which a constraint qualification such as LICQ holds, so the KKT multipliers λ*(a) exist and are unique. If V is differentiable at a (for instance, if x*(·) and λ*(·) are differentiable there), then V'(a) = ∂L/∂a(x*(a), λ*(a), a), where L = f + Σ λ_k g_k. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`hasDerivAt_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsItWOfGlobIt.lean#L95), [`hasDerivAt_intervalIntegral`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/LocalPseudoCoefficientExistenceUnitaryGroup.lean#L147), [`hasDerivAt_local`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/HarishChandraModules/BesselParameterIntegrals/SmoothCyclicVectors/SmoothVec.lean#L69). Descriptions are in the pack.

**C5:** First Welfare Theorem: with locally nonsatiated preferences, every Walrasian equilibrium allocation is Pareto efficient. Second: with convex preferences and production sets, every Pareto efficient allocation can be supported as a price equilibrium with transfers, given an interior-type or cheaper-point condition for a Walrasian equilibrium.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This bundles two separate theorems into one statement. The second part leaves out local nonsatiation, which MWG's Second Welfare Theorem (16.D.1) assumes, and it is vague: an "interior-type or cheaper-point condition" is not stated precisely, and it blurs the gap between price quasi-equilibrium with transfers and price equilibrium with transfers. A precise statement, proposed by a model: (First) If preferences are locally nonsatiated and (x*, y*, p) is a price equilibrium with transfers (in particular a Walrasian equilibrium), then (x*, y*) is Pareto optimal. (Second) If preferences are convex and locally nonsatiated and production sets are convex, then every Pareto optimal allocation (x*, y*) can be supported, for some price vector p ≠ 0 and wealth levels w_i = p·x_i*, as a price quasi-equilibrium with transfers. If in addition each consumer has a cheaper consumption in X_i (some x_i with p·x_i < w_i) and preferences are continuous, it is a price equilibrium with transfers. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

### Social choice

**D1:** Arrow's impossibility theorem: With at least three alternatives and finitely many voters, any social welfare function that satisfies unrestricted domain, weak Pareto, and independence of irrelevant alternatives must be a dictatorship.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_triple`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AbelianSchemeLawProofs/CechHOneVanishesOnOpenOfIsAffineOpen.lean#L330). Descriptions are in the pack.

**D2:** Gibbard-Satterthwaite theorem: With at least three alternatives and finitely many voters, any onto, strategy-proof social choice function with unrestricted domain must be dictatorial.

Answer: no match found.

**D3:** May's theorem: with two alternatives and any finite number of voters, majority rule (with ties allowed) is the unique social choice rule satisfying anonymity, neutrality, and positive responsiveness.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_perm_of_card_false`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsPermOfCardFalse.lean#L235). Descriptions are in the pack.

**D4:** With single-peaked preferences and an odd number of voters, the median ideal point is the Condorcet winner; it beats every other alternative by strict majority.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`card_filter_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/ZuckermanCommutation/ZuckermanFunctors/ZuckermanIngredients.lean#L594), [`exists_cut`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/IwDomCard.lean#L75). Descriptions are in the pack.

**D5:** Sen's impossibility of a Paretian liberal: no social decision function satisfies unrestricted domain, weak Pareto, and minimal liberalism.

Answer: no match found.

### Mechanism design

**E1:** Revelation principle: Any social choice function that can be implemented in dominant strategies or Bayesian Nash equilibrium by some mechanism can also be truthfully implemented in dominant strategies or Bayesian Nash equilibrium by a direct revelation mechanism.

Answer: no match found.

**E2:** Revenue equivalence: with independent private values drawn from a common distribution with an interval support, risk-neutral bidders, and a zero payoff for the lowest type, any two equilibria with the same allocation rule give the same expected revenue.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`marg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/CompactLocalSets/SLocOf.lean#L464). Descriptions are in the pack.

**E3:** VCG: in a quasilinear environment, the efficient allocation rule with Clarke (pivot) payments, or Groves payments in general, is dominant-strategy incentive compatible.

Answer: no match found.

**E4:** Myerson-Satterthwaite: in bilateral trade with independent private values and continuous densities on overlapping supports where gains from trade are possible but not certain, no mechanism is Bayesian incentive compatible, individually rational, ex-post efficient, and budget balanced.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The theorem assumes each value has a continuous density that is strictly positive on a bounded interval, so each type space is connected. That assumption drives the envelope/revenue-equivalence argument, and "continuous densities on overlapping supports" does not state it. Supports with gaps allow more payment flexibility, and the impossibility need not survive. A precise statement, proposed by a model: Let the seller's value have a continuous density that is strictly positive on [a1,b1], and let the buyer's value be independent of it with a continuous density that is strictly positive on [a2,b2]. Suppose the intervals overlap so that trade is sometimes but not always efficient (a2 < b1 and a1 < b2). Then no Bayesian incentive-compatible, interim individually rational mechanism that is ex-post efficient also satisfies budget balance; indeed none can avoid a subsidy from an outside party. Not yet confirmed by a person of the field.

**E5:** Holmstrom (1982): in a team moral hazard problem, no sharing rule that is budget balanced yields an efficient Nash equilibrium effort profile; the result holds without differentiability assumptions.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Holmstrom's impossibility result relies on output being a differentiable (strictly increasing, concave) function of continuous efforts with differentiable costs. The claim that it holds without differentiability is false: when output has kinks, as with complementary inputs, a budget-balanced sharing rule can sustain the efficient effort profile as a Nash equilibrium. A precise statement, proposed by a model: Holmstrom (1982): consider a team in which each agent i chooses effort a_i in an interval at strictly increasing, convex, differentiable cost v_i(a_i). Joint output x(a) is strictly increasing, concave and differentiable, with each ∂x/∂a_i > 0. Then no differentiable sharing rule that exactly balances the budget (Σ s_i(x) = x for all x) has a Pareto-optimal (efficient) effort profile as a Nash equilibrium. Not yet confirmed by a person of the field.

### Revelation of types

**R1:** Myerson's characterization: Bayesian incentive compatibility is equivalent to a monotone interim allocation with payments pinned down by the envelope formula; the optimal auction maximizes virtual surplus.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement combines two results and omits the hypotheses both need: independent private values, linear (quasilinear) utility, and continuous type distributions with positive densities on intervals. It also leaves 'virtual surplus' undefined, ignores that payments are determined only up to the lowest type's payment, and does not state that pointwise virtual-surplus maximization requires regularity (otherwise ironed virtual values are needed). A precise statement, proposed by a model: With independent private values, quasilinear utilities, and each type θ_i drawn from F_i with positive density f_i on [a_i,b_i], a mechanism is Bayesian incentive compatible iff each interim allocation Q_i(θ_i) is nondecreasing and interim payments satisfy P_i(θ_i)=P_i(a_i)+θ_iQ_i(θ_i)−∫_{a_i}^{θ_i}Q_i(s)ds. Under individual rationality the seller's expected revenue equals expected virtual surplus Σ_i ψ_i(θ_i)q_i(θ) with ψ_i(θ_i)=θ_i−(1−F_i(θ_i))/f_i(θ_i), minus Σ_i P_i(a_i) terms set to zero at the optimum. If each ψ_i is increasing (regularity), the optimal auction allocates to the bidder with the highest nonnegative ψ_i; otherwise it maximizes ironed virtual surplus. Not yet confirmed by a person of the field.

### Existence of correlated equilibrium

**R2:** The set of correlated equilibria of a finite game is a nonempty polytope; it contains the Nash equilibria.

Answer: no match found.

### Minimax theorem

**R3:** Von Neumann's minimax theorem: in a finite two-player zero-sum game, max-min equals min-max in mixed strategies.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`dot_mulVec_left`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsCartanInvolutionHyperbolicSwapExtension.lean#L42). Descriptions are in the pack.

### Supermodular games

**R4:** Topkis' monotonicity theorem: in a supermodular game the best responses are monotone, and pure Nash equilibria form a nonempty complete lattice.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Without compact strategy sets and upper semicontinuous payoffs, best responses can be empty and no pure equilibrium need exist. 'Monotone' is also left undefined: the result is monotonicity in the strong set order, or of the greatest and least selections. The statement also merges two results: Topkis' monotone comparative statics theorem and the lattice structure of equilibria (Topkis 1979; Zhou 1994). A precise statement, proposed by a model: (Topkis) If X is a lattice, T is a poset, and f(x,t) is supermodular in x and has increasing differences in (x,t), then argmax_{x∈X} f(x,t) is increasing in t in the strong set order. (Topkis 1979; Zhou 1994) In a supermodular game where each strategy set is a nonempty compact (complete) lattice and each payoff is upper semicontinuous in the player's own strategy, best-response correspondences are nonempty and increasing in the strong set order, and the set of pure-strategy Nash equilibria is a nonempty complete lattice. Not yet confirmed by a person of the field.

### Existence with incomplete information

**R5:** Bayesian games with finitely many types and actions have Bayesian Nash equilibria. Milgrom-Weber: with absolutely continuous information, distributional strategies give equilibrium existence.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement joins two different results: Nash/Harsanyi existence for finite Bayesian games, and the Milgrom–Weber theorem. The Milgrom–Weber part leaves out the hypotheses it needs: compact metric action spaces, equicontinuous payoffs, and absolute continuity of the joint type distribution with respect to the product of its marginals. Without these the claim is not a checkable theorem; for example, it fails with discontinuous payoffs or non-compact action sets. A precise statement, proposed by a model: Milgrom–Weber (1985): consider a Bayesian game with finitely many players in which each player's action space is a compact metric space and each player's type space is a complete separable metric space. Suppose the payoffs are equicontinuous in actions and the joint distribution of types is absolutely continuous with respect to the product of its marginals. Then the game has a Bayesian Nash equilibrium in distributional strategies. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`continuous_iSup_fin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/ThetaCellCovers/KernelDiagonalIntegrableHolds.lean#L47). Descriptions are in the pack.
