# What the proof holds for high-dimensional statistics and random matrices

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 1. For 7 it holds only general lemmas, and for 22 no match was found. On its route, the proof relies on 1 published results that the field uses itself and 3 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 1 | 1 |
| only a lemma that a proof of it could use | 7 | 19 |
| no match found | 22 | 10 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Concentration of measure | 6 | 0 | 0 | 4 | 2 |
| Random matrix theory | 7 | 0 | 0 | 0 | 7 |
| Dimension reduction | 4 | 0 | 0 | 0 | 4 |
| Covariance estimation | 4 | 0 | 0 | 2 | 2 |
| High-dimensional inference | 4 | 0 | 0 | 0 | 4 |
| Sub-gaussian tail equivalence | 1 | 0 | 0 | 1 | 0 |
| Covering and packing numbers | 1 | 0 | 1 | 0 | 0 |
| Gaussian complexity bounds | 1 | 0 | 0 | 0 | 1 |
| Efron-stein inequality | 1 | 0 | 0 | 0 | 1 |
| Sparse regression rates | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/high-dimensional-statistics.needs.json` and `packs/high-dimensional-statistics.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+high-dimensional-statistics%3A+); the form asks for the same three things.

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

- **A definition:** [IsHaarOn](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/HermitianCurvature/StatementB.lean#L91) [definition that the proof introduces]. Haar measure on compact matrix groups (orthogonal, unitary) is the defining distribution of the circular and Haar ensembles in random matrix theory. In the proof: a definition of the proof that 1,272 declarations need; its statement needs 4 definitions of the proof.

About objects the field works with, named by both models:

- **Derived from hypotheses, not proved outright:** [Weyl integration formula over a compact real form group](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/WeylIntegrationSum.lean#L18). Eigenvalue densities of random matrices from Haar measure on compact groups use Weyl integration over the maximal torus. In the proof: a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement; its statement needs 14 definitions of the proof.
- **A theorem of the proof:** [The Riemann Hypothesis holds for the Riemann zeta function](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Main.lean) [theorem on the main line of the proof]. Montgomery–Odlyzko statistics of zeta zeros matching GUE eigenvalue spacings link random matrix theory to the zeros RH concerns. In the proof: a theorem of the proof, 0 steps from the main theorem; its statement needs 0 definitions of the proof.
- **A theorem of the proof:** [The Riemann Hypothesis holds, derived from a supporting result](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Supplements/Kernels/MainTheorems.lean) [theorem on the main line of the proof]. Random matrix theory studies the Montgomery–Odlyzko correspondence between zeta zero spacings and GUE eigenvalue statistics. In the proof: a theorem of the proof, 1 steps from the main theorem; its statement needs 0 definitions of the proof.

One of the two models named 10 more; they are in `packs/high-dimensional-statistics.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| R2 | [`exists_net_card_le_of_subset_closedBall`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/HaarBallGrowthUnitaryJ.lean#L32) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | no |

## Every fact on the list

### Concentration of measure

**A1:** Hoeffding's inequality: For independent bounded random variables X_1, ..., X_n with a_i <= X_i <= b_i almost surely, the probability that sum_i (X_i - E[X_i]) >= t for t >= 0 is at most exp(-2 t^2 / sum_i (b_i - a_i)^2).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`integral_le_of_ae_le_affine`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/IntegralLeOfAeLeAffine.lean#L42), [`one_add_pow_mul_exp_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MembershipProofs/NormIteratedFDerivCexpCompLe.lean#L22). Descriptions are in the pack.

**A2:** Bernstein's inequality: For independent zero-mean random variables X_1, ..., X_n bounded almost surely by M with total variance v = sum_i E[X_i^2], the probability that |sum_i X_i| >= t is at most 2 exp(-(t^2 / 2) / (v + M t / 3)) for all t >= 0.

Answer: no match found.

**A3:** McDiarmid's bounded differences inequality: If f(X_1, ..., X_n) of independent random variables satisfies |f(x) - f(x')| <= c_i whenever x and x' differ only in the i-th coordinate, then P(f(X) - E[f(X)] >= t) <= exp(-2 t^2 / sum_i c_i^2) for all t >= 0.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`marg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/CompactLocalSets/SLocOf.lean#L464). Descriptions are in the pack.

**A4:** For standard normal X in R^n and L-Lipschitz f, P(|f(X) - E f(X)| >= t) <= 2 exp(-t^2/(2L^2)) for all t >= 0.

Answer: no match found.

**A5:** Hanson-Wright inequality: For a vector X of independent zero-mean sub-Gaussian random variables with sub-Gaussian norm at most K and an n by n matrix A, P(|X^T A X - E[X^T A X]| >= t) <= 2 exp(-c min(t^2 / (K^4 ||A||_F^2), t / (K^2 ||A||_op))) for an absolute constant c > 0.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`opNorm_sq_le_hs`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/HilbertSchmidtLowerBoundInverseDifferent.lean#L23), [`sq_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/TwistedLiftFlipInvariant.lean#L938). Descriptions are in the pack.

**A6:** For a product measure P and measurable A, E exp(d_T(X,A)^2/4) <= 1/P(A). Consequently convex L-Lipschitz f of independent variables in [0,1] concentrate around the median at sub-Gaussian rate.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbol d_T is never defined, so the first inequality cannot be checked as written. The statement also packs two facts together, the convex-distance inequality and its corollary, and the corollary does not say which norm the Lipschitz condition uses or give an explicit tail bound. A precise statement, proposed by a model: Let P = μ_1⊗…⊗μ_n on Ω_1×…×Ω_n and let A be measurable with P(A)>0. Define d_T(x,A) = sup_{α≥0, |α|_2=1} inf_{y∈A} Σ_i α_i 1{x_i≠y_i}; then E_P exp(d_T(X,A)^2/4) ≤ 1/P(A). As a consequence, if X_1,…,X_n are independent with values in [0,1] and f:[0,1]^n→R is convex and L-Lipschitz with respect to the Euclidean norm, with median M, then P(|f(X)−M| ≥ t) ≤ 4 exp(−t^2/(4L^2)) for all t>0. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`holder_lintegral_prod_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/FlagUnipotentLattices/MinkowskiFactorialBounds/BlockMinorSumCounterexample.lean#L743), [`lintegral_prod_infinitePi`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueStdHermitianFibreProductOfRankGeThre.lean#L37). Descriptions are in the pack.

### Random matrix theory

**B1:** Wigner's semicircle law: For an n by n symmetric random matrix with independent upper-triangular entries of mean zero and variance 1/n and bounded moments, the empirical spectral distribution converges weakly almost surely as n -> infinity to the semicircle distribution supported on [-2, 2] with density sqrt(4 - x^2) / (2 pi).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. "Bounded moments" is attached to the entries, which have variance 1/n. Taken literally it is satisfied by sparse entries for which the Lindeberg condition fails. The theorem needs the moment bound on the rescaled entries sqrt(n)·X_ij, uniformly in n, or a Lindeberg-type condition. A precise statement, proposed by a model: Let W_n = X_n/sqrt(n), where X_n is real symmetric and its entries x_ij (i ≤ j) are independent with mean 0 and variance 1. Assume sup_n max_{i,j} E|x_ij|^{2+δ} < ∞ for some δ>0, or more generally Lindeberg's condition (1/n^2) Σ_{i,j} E[|x_ij|^2 1{|x_ij| > η sqrt(n)}] → 0 for every η>0. Then the empirical spectral distribution of W_n converges weakly almost surely to the semicircle law with density sqrt(4 - x^2)/(2π) on [-2, 2]. Not yet confirmed by a person of the field.

**B2:** Marchenko-Pastur law: For an n by p matrix X with i.i.d. entries of mean zero and variance 1, as n, p -> infinity with p/n -> gamma in (0, infinity), the empirical spectral distribution of (1/n) X^T X converges weakly almost surely to the Marchenko-Pastur distribution with parameter gamma.

Answer: no match found.

**B3:** For n by p X with i.i.d. entries (mean 0, variance 1, finite fourth moment), p/n -> gamma in (0,1), the largest and smallest eigenvalues of X^T X/n converge a.s. to (1+sqrt(gamma))^2 and (1-sqrt(gamma))^2, with all entries on a common array.

Answer: no match found.

**B4:** For spiked covariance with spike ell > 1 and p/n -> gamma, the top sample eigenvalue converges to ell(1 + gamma/(ell-1)) if ell > 1+sqrt(gamma), and to (1+sqrt(gamma))^2 otherwise.

Answer: no match found.

**B5:** Matrix Bernstein inequality: For independent zero-mean d by d symmetric random matrices X_1, ..., X_n with ||X_i||_op <= M almost surely and sigma^2 = ||sum_i E[X_i^2]||_op, P(||sum_i X_i||_op >= t) <= 2 d exp(-(t^2 / 2) / (sigma^2 + M t / 3)) for all t >= 0.

Answer: no match found.

**B6:** For an n by p matrix A with independent isotropic sub-Gaussian rows, with probability at least 1 - 2exp(-ct^2): sqrt(n) - C K^2 (sqrt(p)+t) <= s_min(A) <= s_max(A) <= sqrt(n) + C K^2 (sqrt(p)+t).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The constant K is never defined; it should be the maximum sub-Gaussian norm of the rows. The statement also leaves out the mean-zero assumption on the rows and does not say what c and C are, namely absolute constants. A precise statement, proposed by a model: Let A be an n×p matrix whose rows A_i are independent, mean-zero, isotropic sub-Gaussian random vectors in R^p, and let K = max_i ||A_i||_{ψ2}. Then for every t ≥ 0, with probability at least 1 − 2exp(−t^2), sqrt(n) − C K^2 (sqrt(p) + t) ≤ s_min(A) ≤ s_max(A) ≤ sqrt(n) + C K^2 (sqrt(p) + t), where C is an absolute constant (Vershynin, HDP Theorem 4.6.1). Not yet confirmed by a person of the field.

**B7:** For Gaussian G, g, h and compact U, V: P(min_u max_v <Gu,v>+psi(u,v) < t) <= 2 P(min_u max_v ||u||<g,v> + ||v||<h,u> + psi(u,v) <= t).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the Gaussian Min-max Theorem (Gordon, in CGMT form), but the statement leaves out the hypotheses it depends on. It does not say that G, g, h are independent with i.i.d. standard normal entries, it does not give their dimensions, and it never introduces psi or requires it to be continuous. A precise statement, proposed by a model: Let G ∈ R^{m×n}, g ∈ R^m and h ∈ R^n be independent, each with i.i.d. N(0,1) entries. Let U ⊂ R^n and V ⊂ R^m be compact, and let psi: U×V → R be continuous. Then for every real t, P(min_{u∈U} max_{v∈V} <Gu,v> + psi(u,v) < t) ≤ 2 P(min_{u∈U} max_{v∈V} ||u||<g,v> + ||v||<h,u> + psi(u,v) ≤ t). Not yet confirmed by a person of the field.

### Dimension reduction

**C1:** For N points in R^d and epsilon in (0,1), there is a linear map into R^k with k = O(log N / epsilon^2) preserving all squared pairwise distances within 1 +/- epsilon.

Answer: no match found.

**C2:** Restricted Isometry Property for sub-Gaussian matrices: An m by n matrix A with i.i.d. sub-Gaussian entries of mean zero and variance 1/m satisfies the s-sparse Restricted Isometry Property with constant delta_s in (0, 1) with high probability provided m >= C delta_s^(-2) s log(e n / s).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The constant C cannot be absolute. It must depend on the sub-Gaussian norm K of the normalized entries sqrt(m)·A_ij, and the statement never says so; 'with high probability' is also left unquantified. If C is read as absolute, the claim fails: take sqrt(m)·A_ij = ±p^(-1/2) with probability p and 0 otherwise, with p = 1/m^2. Then columns of A are zero with probability close to 1, so RIP fails even for s = 1. A precise statement, proposed by a model: Let A be m×n with i.i.d. mean-zero entries of variance 1/m such that ||sqrt(m)·A_ij||_{psi_2} <= K. There are constants C, c > 0 depending only on K such that, for delta in (0,1), if m >= C delta^(-2) s log(en/s), then A satisfies the s-sparse RIP with constant delta (i.e. (1-delta)||x||_2^2 <= ||Ax||_2^2 <= (1+delta)||x||_2^2 for all s-sparse x) with probability at least 1 - 2exp(-c delta^2 m). Not yet confirmed by a person of the field.

**C3:** Every n-dimensional normed space has a k-dimensional subspace that is (1+epsilon)-isomorphic to Euclidean space with k >= c epsilon^2 log n.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is Dvoretzky's theorem with Gordon's ε² dependence, and it is true in spirit. But the range of ε and the nature of c are not stated. With ε unrestricted the bound is false: c ε² log n exceeds n for large ε, while k can be at most n. A precise statement, proposed by a model: There is an absolute constant c>0 such that for every n and every 0<ε<1, every n-dimensional normed space X has a subspace E of dimension k ≥ c ε² log n with d(E, ℓ_2^k) ≤ 1+ε. Not yet confirmed by a person of the field.

**C4:** If S is a subset of the unit sphere S^{n-1} with Gaussian width w(S) < sqrt(m) - 1/(4 sqrt(m)), then a random subspace of codimension m misses S with probability at least 1 - 3.5 exp(-(m/(sqrt(m)+1) - w(S))^2/18).

Answer: no match found.

### Covariance estimation

**D1:** Sample covariance operator norm bound: For n i.i.d. zero-mean sub-Gaussian random vectors X_1, ..., X_n in R^p with covariance Sigma, the sample covariance Sigma_hat = (1/n) sum_i X_i X_i^T satisfies ||Sigma_hat - Sigma||_op <= C ||Sigma||_op (sqrt((p + t) / n) + (p + t) / n) with probability at least 1 - 2 exp(-t).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The bound needs the sub-Gaussian constant K, with ||<X,x>||_psi2 <= K ||<X,x>||_L2 for all x, and it holds with C K^2 in place of C. Bare sub-Gaussianity does not control the sub-Gaussian norm relative to Sigma, so no universal constant C works. A precise statement, proposed by a model: Let X_1, ..., X_n be i.i.d. zero-mean random vectors in R^p with covariance Sigma such that ||<X,x>||_psi2 <= K ||<X,x>||_L2 for all x in R^p. Then for every t >= 0, with probability at least 1 - 2exp(-t), ||Sigma_hat - Sigma||_op <= C K^2 ||Sigma||_op (sqrt((p+t)/n) + (p+t)/n), where C is an absolute constant. Not yet confirmed by a person of the field.

**D2:** Davis-Kahan: for symmetric A and A_hat, ||sin Theta(V, V_hat)||_op <= C ||A_hat - A||_op / delta, where delta is the gap between eigenvalues of A in V and the spectrum of A_hat outside V_hat.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. V and V_hat are never defined. The statement does not say they are the eigenspaces of A and A_hat for corresponding sets of eigenvalues, or that they have equal dimension. The constant C is unspecified, and delta > 0 is not assumed. As written it does not pin down a checkable inequality. A precise statement, proposed by a model: Let A and A_hat be real symmetric matrices. Let V be an orthonormal basis of the invariant subspace of A for its eigenvalues in an interval [a,b]. Let V_hat be an orthonormal basis, of the same dimension, of the invariant subspace of A_hat for its eigenvalues in [a,b]. If every other eigenvalue of A_hat lies outside (a-δ, b+δ) for some δ > 0, then ||sin Θ(V, V_hat)||_op ≤ ||A_hat − A||_op / δ. If instead δ is only the minimum distance between the two eigenvalue sets, the bound holds with C = π/2 (Bhatia–Davis–McIntosh). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`coefA_decomp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/TensorRepresentations/CoefAInnerEqZero.lean#L21), [`inner_span_eq_zero_of_eigenvalue_gt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/TensorRepresentations/CoefAInnerEqZero.lean#L83), [`le_eigenvalue_of_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSemisimpleRepresentationTprodChevalley.lean#L517), [`norm_eigen_le_pow_mul_norm_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/UnitaryGlProjectionLevelSumSqLe.lean#L162). Descriptions are in the pack.

**D3:** Weyl's inequality: For any two d by d Hermitian matrices A and B, the k-th largest eigenvalues satisfy |lambda_k(A + B) - lambda_k(A)| <= ||B||_op for all k = 1, ..., d.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`le_eigenvalue_of_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSemisimpleRepresentationTprodChevalley.lean#L517). Descriptions are in the pack.

### High-dimensional inference

**D4:** Dudley's entropy integral inequality: For a zero-mean sub-Gaussian process (X_t)_{t in T} with respect to a metric d, the expected supremum E[sup_{t in T} X_t] is at most C times the integral from 0 to infinity of sqrt(log N(T, d, epsilon)) d epsilon, where N(T, d, epsilon) is the covering number.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what "sub-Gaussian process with respect to a metric d" means: Dudley's bound needs sub-Gaussian increments controlled by d, not merely sub-Gaussian marginals. It also omits the increment constant K from the bound and does not say that C is an absolute constant (plus the usual separability caveat for the supremum). A precise statement, proposed by a model: Let (X_t)_{t in T} be a mean-zero random process on a metric space (T,d) with sub-Gaussian increments, ||X_t - X_s||_{psi_2} <= K d(t,s) for all t,s in T (T countable or the process separable). Then E sup_{t in T} X_t <= C K ∫_0^∞ sqrt(log N(T,d,ε)) dε, where N(T,d,ε) is the ε-covering number of T and C is an absolute constant. Not yet confirmed by a person of the field.

**D5:** Sudakov's minoration inequality: For a centered Gaussian process (X_t)_{t in T} with canonical metric d(s, t) = sqrt(E[(X_s - X_t)^2]), the expected supremum E[sup_{t in T} X_t] is at least c sup_{epsilon > 0} epsilon sqrt(log N(T, d, epsilon)) for an absolute constant c > 0.

Answer: no match found.

**D6:** Slepian: for centered Gaussian processes with E X_t^2 = E Y_t^2 and E(X_s-X_t)^2 <= E(Y_s-Y_t)^2, we have P(sup X_t >= u) <= P(sup Y_t >= u) for all u, hence E sup X <= E sup Y.

Answer: no match found.

**D7:** Sudakov-Fernique inequality: If (X_t)_{t in T} and (Y_t)_{t in T} are centered Gaussian processes such that E[(X_s - X_t)^2] <= E[(Y_s - Y_t)^2] for all s, t in T, then E[sup_{t in T} X_t] <= E[sup_{t in T} Y_t].

Answer: no match found.

### Covariance estimation

**D8:** For independent PSD d by d matrices with lambda_max(X_i) <= M, with mu_min = lambda_min(sum E X_i): P(lambda_min(sum X_i) <= (1-delta) mu_min) <= d [e^{-delta}/(1-delta)^{1-delta}]^{mu_min/M}, with analogous upper tail for mu_max.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The lower-tail bound is right, but the range of delta (0 <= delta < 1) is never stated. The 'analogous upper tail for mu_max' is too vague to check, and it bundles a second result into the statement without giving its form. A precise statement, proposed by a model: Let X_1,...,X_n be independent random d×d Hermitian PSD matrices with lambda_max(X_i) <= M almost surely, and set mu_min = lambda_min(sum E X_i) and mu_max = lambda_max(sum E X_i). Then for 0 <= delta < 1, P(lambda_min(sum X_i) <= (1-delta) mu_min) <= d [e^{-delta}/(1-delta)^{1-delta}]^{mu_min/M}. For delta >= 0, P(lambda_max(sum X_i) >= (1+delta) mu_max) <= d [e^{delta}/(1+delta)^{1+delta}]^{mu_max/M}. Not yet confirmed by a person of the field.

### Sub-gaussian tail equivalence

**R1:** Equivalent characterizations of sub-Gaussian and sub-exponential variables via tails, moments and MGFs, and the sub-exponential product property.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This names a group of results (equivalent characterizations of sub-Gaussian variables, the same for sub-exponential variables, and the product property) without stating any of them. It gives no hypotheses, constants or inequalities, so it cannot be checked, and it bundles several distinct theorems into one entry. A precise statement, proposed by a model: (Vershynin, Prop. 2.5.2) For a random variable X, the following properties hold with parameters K_i differing by at most absolute constant factors: (i) P(|X|≥t) ≤ 2exp(−t²/K_1²) for all t≥0; (ii) ‖X‖_{L^p} ≤ K_2√p for all p≥1; (iii) E exp(λ²X²) ≤ exp(K_3²λ²) for |λ| ≤ 1/K_3; (iv) E exp(X²/K_4²) ≤ 2; and, if additionally EX=0, these are equivalent to (v) E exp(λX) ≤ exp(K_5²λ²) for all λ∈ℝ. The sub-exponential analogue (Prop. 2.7.1) uses tails 2exp(−t/K_1), moments K_2 p, the bound E exp(λ|X|) ≤ exp(K_3λ) for 0≤λ≤1/K_3, the bound E exp(|X|/K_4) ≤ 2, and, for mean-zero X, E exp(λX) ≤ exp(K_5²λ²) for |λ| ≤ 1/K_5. Separately (Lemma 2.7.7), if X and Y are sub-Gaussian, then XY is sub-exponential with ‖XY‖_{ψ1} ≤ ‖X‖_{ψ2}‖Y‖_{ψ2}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`eLpNorm_two_le_ofReal_sqrt_of_integral_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/LevelZeroPairingEqIntegralInnerTopVectors.lean#L176), [`pow_mul_exp_neg_mul_sq_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SquareIntegrability/IntegrableNormPowMulExpNegMulNormSq.lean#L47). Descriptions are in the pack.

### Covering and packing numbers

**R2:** The epsilon-net of the unit sphere in R^n has cardinality at most (1+2/epsilon)^n, and operator norms are controlled by nets.

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check and combines two facts. "The epsilon-net" does not say that one exists with that size, and not every net is that small. "Operator norms are controlled by nets" gives no quantitative bound and no condition on epsilon. A precise statement, proposed by a model: For every epsilon > 0 there exists an epsilon-net N of the unit sphere S^{n-1} in R^n with |N| <= (1+2/epsilon)^n. Moreover, if N is an epsilon-net of S^{n-1} and M is a delta-net of S^{m-1} with epsilon, delta in [0,1/2), then for every m x n matrix A, ||A|| <= (1-epsilon-delta)^{-1} sup_{x in N, y in M} <Ax, y>; for example, with epsilon = delta = 1/4 this gives ||A|| <= 2 sup_{x in N, y in M} <Ax, y>. Not yet confirmed by a person of the field.

- [`exists_net_card_le_of_subset_closedBall`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/HaarBallGrowthUnitaryJ.lean#L32) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let E be a finite-dimensional real normed vector space, let R ≥ 0 and δ > 0 be real numbers, and let S be a subset of the closed ball of radius R centered at the origin. Then there is a finite subset T of S with at most (1 + 2R/δ)^(dim E) elements such that every point of S is within distance δ of some point of T.
- Lemmas that a proof could use (4): [`card_le_of_separated`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/VolumeOfBallBound.lean#L75), [`card_le_of_separated_of_norm_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PPacking.lean#L19), [`exists_finset_clm_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CuspRapidDecaySiegelGLOfFinite.lean#L322), [`pack`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/PackingSeparation.lean#L21). Descriptions are in the pack.

### Gaussian complexity bounds

**R3:** For N Gaussian variables with variance at most sigma^2, E max <= sigma sqrt(2 log N).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement leaves out the hypothesis that the Gaussian variables are centered (mean zero). Without it the bound fails, since adding a constant to every variable shifts E max by that constant. A precise statement, proposed by a model: If X_1, ..., X_N are centered Gaussian random variables, not necessarily independent, with Var(X_i) <= sigma^2 for every i, then E max_{i <= N} X_i <= sigma sqrt(2 log N). Not yet confirmed by a person of the field.

### Efron-stein inequality

**R4:** Var f(X) <= (1/2) sum_i E[(f(X) - f(X^{(i)}))^2], with X^{(i)} having coordinate i resampled.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. This is the Efron–Stein inequality, but the statement omits the essential hypothesis that X = (X_1,...,X_n) has independent coordinates. It also does not say that f(X) must be square-integrable or what "resampled" means (X_i replaced by an independent copy X_i'). Without independence the inequality fails. A precise statement, proposed by a model: Let X = (X_1,...,X_n) have independent components, let X' = (X_1',...,X_n') be an independent copy of X, and let X^{(i)} = (X_1,...,X_{i-1},X_i',X_{i+1},...,X_n). If f is measurable with E f(X)^2 < ∞, then Var f(X) ≤ (1/2) Σ_{i=1}^n E[(f(X) − f(X^{(i)}))^2]. Not yet confirmed by a person of the field.

### Sparse regression rates

**R5:** Lasso with lambda ~ sigma sqrt(log p/n) under a restricted eigenvalue condition has squared error of order s log p / n.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines s (the support size of a sparse θ*), the noise model, or column normalization. It omits that λ must be at least a suitable constant times σ√(log p/n), it does not say which norm the error is measured in, it hides the dependence on the restricted eigenvalue constant κ, and it leaves out that the bound holds only with high probability. A precise statement, proposed by a model: Let y = Xθ* + w, where θ* is supported on S with |S| = s, w has i.i.d. σ-sub-Gaussian entries, and the columns of X satisfy max_j ||X_j||_2/√n ≤ 1. Assume X satisfies the restricted eigenvalue condition (1/n)||XΔ||_2^2 ≥ κ||Δ||_2^2 for all Δ with ||Δ_{S^c}||_1 ≤ 3||Δ_S||_1. Then for λ_n = 2σ(√(2 log p/n) + δ), any Lasso solution satisfies ||θ̂ − θ*||_2^2 ≤ 9 s λ_n^2/κ^2, which is of order σ^2 s log p/(κ^2 n), with probability at least 1 − 2e^{−nδ^2/2}. Not yet confirmed by a person of the field.
