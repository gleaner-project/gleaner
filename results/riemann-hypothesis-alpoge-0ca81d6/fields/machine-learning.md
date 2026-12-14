# What the proof holds for machine learning theory

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 1. For 13 it holds only general lemmas, and for 16 no match was found. On its route, the proof relies on 2 published results that the field uses itself and 0 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 1 | 5 |
| only a lemma that a proof of it could use | 13 | 20 |
| no match found | 16 | 5 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Generalisation bounds | 7 | 0 | 0 | 4 | 3 |
| Kernels and rkhs | 6 | 0 | 1 | 5 | 0 |
| Approximation by networks | 6 | 0 | 0 | 1 | 5 |
| Convergence of gradient methods | 6 | 0 | 0 | 1 | 5 |
| Double descent and interpolation | 1 | 0 | 0 | 1 | 0 |
| Neural tangent kernel | 1 | 0 | 0 | 1 | 0 |
| No free lunch | 1 | 0 | 0 | 0 | 1 |
| Fundamental theorem pac | 1 | 0 | 0 | 0 | 1 |
| Dudley entropy integral | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/machine-learning.needs.json` and `packs/machine-learning.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+machine-learning%3A+); the form asks for the same three things.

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

- **A theorem of the proof:** [Literature assumptions imply resolution of singularities in characteristic zero](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean) [theorem on the main line of the proof]. Watanabe's singular learning theory uses Hironaka's resolution of singularities to put the KL divergence into normal crossing form and compute learning coefficients. In the proof: a theorem of the proof, 6 steps from the main theorem; its statement needs 6 definitions of the proof.
- **A theorem of the proof:** [Literature statements imply principalisation with normal crossings in characteristic zero](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean) [theorem on the main line of the proof]. Watanabe's singular learning theory applies Hironaka resolution / principalisation to the KL divergence to obtain normal crossings and the real log canonical threshold. In the proof: a theorem of the proof, 6 steps from the main theorem; its statement needs 7 definitions of the proof.

One of the two models named 5 more; they are in `packs/machine-learning.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| B6 | [`fourier_nonneg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/UnitaryRepFormalDegreeBound.lean#L320) | special case | both models | not found in the base library by the checks | no |

## Every fact on the list

### Generalisation bounds

**A1:** Hoeffding's inequality: if X_1, ..., X_m are independent random variables with a_i <= X_i <= b_i almost surely, then for any t > 0, the probability that the sum of (X_i - E[X_i]) exceeds t is at most exp(-2 t^2 / sum_{i=1}^m (b_i - a_i)^2).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`integral_le_of_ae_le_affine`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/IntegralLeOfAeLeAffine.lean#L42). Descriptions are in the pack.

**A2:** Vapnik-Chervonenkis generalization bound: for a binary hypothesis class H of finite VC dimension d, with probability at least 1 - delta over an i.i.d. sample of size m, every h in H has true risk minus empirical risk at most O(sqrt((d ln(m/d) + ln(1/delta)) / m)).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The O(·) hides an unstated regime. With ln(m/d) in place of ln(em/d) (or ln(2em/d)), a single constant cannot work. At m = d with delta close to 1, the expression is near 0, but for a class shattering d points the uniform deviation is a constant. The statement also never says that m ≥ d is required or that risk means 0-1 loss. A precise statement, proposed by a model: Let H be a class of {0,1}-valued functions with VC dimension d < ∞, and take risk under the 0-1 loss. For any distribution and any m ≥ d, with probability at least 1 − δ over an i.i.d. sample of size m, every h in H satisfies R(h) − R̂_m(h) ≤ sqrt(2d ln(em/d)/m) + sqrt(ln(1/δ)/(2m)). Equivalently, the gap is at most C·sqrt((d ln(em/d) + ln(1/δ))/m) for a universal constant C. Not yet confirmed by a person of the field.

**A3:** Sauer-Shelah lemma: if a hypothesis class H of binary functions has VC dimension d, then for any sample size m >= d, the growth function Pi_H(m) is at most sum_{i=0}^d (m choose i), which is bounded by (e m / d)^d.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`choose_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovGeometry/CSandwichStC.lean#L75), [`sum_choose_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerT2.lean#L488), [`sum_choose_succ`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/DiscreteValuationNumbers/PHsymmShift.lean#L70), [`sum_range_succ_choose_mul_eq_add_shift`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UnramifiedDepth/SumEqOfIsHomogeneous.lean#L418). Descriptions are in the pack.

**A4:** Rademacher complexity generalization bound: if the loss function is bounded in [0, 1], then with probability at least 1 - delta over an i.i.d. sample S of size m, every h in H satisfies L(h) <= L_S(h) + 2 R_m(l o H) + sqrt(ln(1/delta) / (2m)), where R_m is the Rademacher complexity.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`integral_le_of_ae_le_affine`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/IntegralLeOfAeLeAffine.lean#L42). Descriptions are in the pack.

**A5:** McDiarmid's bounded differences inequality: if f(X_1, ..., X_m) is a function of independent random variables such that changing X_i changes f by at most c_i, then P(f - E[f] >= t) <= exp(-2 t^2 / sum_{i=1}^m c_i^2) for all t > 0.

Answer: no match found.

**A6:** PAC-Bayes (McAllester/Maurer): for a fixed prior P, with probability at least 1-delta over an i.i.d. sample of size m, simultaneously for all posteriors Q, E_Q[L(h)] - E_Q[L_S(h)] <= sqrt((KL(Q||P) + ln(2 sqrt(m)/delta)) / (2m)).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement never says the loss is bounded in [0,1]. The bound depends on that range, and it fails for losses with a larger range. A careful statement also notes the mild sample-size condition (m >= 8 in Maurer's version) and that P must be chosen independently of the sample. A precise statement, proposed by a model: Let the loss take values in [0,1], let P be a prior over hypotheses chosen independently of the sample, and let m >= 8. Then with probability at least 1-delta over an i.i.d. sample S of size m, simultaneously for all posteriors Q, E_Q[L(h)] - E_Q[L_S(h)] <= sqrt((KL(Q||P) + ln(2 sqrt(m)/delta)) / (2m)). Not yet confirmed by a person of the field.

**A7:** For finite A in R^m, the empirical Rademacher complexity (1/m) E sup_{a in A} <sigma, a> is at most max_a ||a||_2 * sqrt(2 ln|A|) / m.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`sum_le_sqrt_card_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/NormLineSectionPow.lean#L73). Descriptions are in the pack.

### Kernels and rkhs

**B1:** Moore-Aronszajn theorem: for every symmetric positive definite kernel k: X x X -> R, there exists a unique Hilbert space H of functions on X for which k is the reproducing kernel.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_rep`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsIntertwinerOfInvariantPairingAdmissible.lean#L115), [`form_cs`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/ArithmeticGapBounds/SGapOf.lean#L153). Descriptions are in the pack.

**B2:** Representer theorem: for a reproducing kernel Hilbert space H with kernel k, any minimizer of the regularized empirical risk sum_{i=1}^m L(y_i, f(x_i)) + lambda g(||f||_H) where g is strictly increasing lies in the linear span of {k(., x_1), ..., k(., x_m)}.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never requires λ > 0. With λ = 0 the regularizer disappears, and any minimizer plus a nonzero function orthogonal to the span (one vanishing at every x_i) is still a minimizer, so the conclusion fails. The word 'regularized' suggests λ > 0, and a careful statement says so. A precise statement, proposed by a model: Let H be an RKHS of real-valued functions on X with kernel k, and let x_1,...,x_m ∈ X and y_1,...,y_m be given. Let L be an arbitrary loss, λ > 0, and g:[0,∞)→ℝ strictly increasing. Then every minimizer f ∈ H of Σ_{i=1}^m L(y_i, f(x_i)) + λ g(||f||_H) has the form f = Σ_{i=1}^m α_i k(·, x_i) for some α ∈ ℝ^m. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`riesz_and_eigenvector_of_sesq_on_fun_space`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/RieszEigenvectorSesquilinearFunctionSpace.lean#L49). Descriptions are in the pack.

**B3:** Mercer's theorem: if k: X x X -> R is a continuous symmetric positive definite kernel on a compact domain X with a finite Borel measure, then k(x, y) = sum_{j=1}^infinity lambda_j phi_j(x) phi_j(y) where the eigenvalues lambda_j >= 0 and the series converges absolutely and uniformly.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what φ_j and λ_j are: they should be the orthonormal eigenfunctions in L²(X, μ) and the eigenvalues of the integral operator T_k f(x) = ∫ k(x,y) f(y) dμ(y), with φ_j taken as their continuous representatives. It also omits the assumption that μ has full support (every nonempty open set has positive measure); without it, the uniform convergence on all of X can fail outside supp μ. A precise statement, proposed by a model: Let X be a compact metric space and μ a finite Borel measure on X with supp μ = X, and let k: X×X→R be continuous, symmetric and positive semidefinite. Let (λ_j, φ_j) be the eigenvalues and L²(μ)-orthonormal eigenfunctions of T_k f(x) = ∫ k(x,y) f(y) dμ(y), with φ_j taken as their continuous representatives. Then λ_j ≥ 0 and k(x,y) = Σ_j λ_j φ_j(x) φ_j(y), where the series converges absolutely and uniformly on X×X. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`exists_hilbertBasis_eigenvectors_hasSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/CompactSelfAdjoint.lean#L157), [`integrable_of_cont_cs`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/InertPlaceTransformingCharacterEqOne.lean#L1132), [`tsum_setIntegral_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsCompOfIsTraceClass.lean#L355). Descriptions are in the pack.

**B4:** Reproducing property: in a reproducing kernel Hilbert space H with kernel k, for every function f in H and every point x in X, f(x) = <f, k(., x)>_H.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`exists_repr_on_finiteDimensional`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/FockSpaceContainsDiscreteSeriesTensor.lean#L387), [`riesz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ThetaChainStepPositiveScalarStandingHypothesesStatement.lean#L543), [`riesz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ClassSumsEqPairingsTopChainLiftsStatement.lean#L528). Descriptions are in the pack.

**B5:** Rademacher complexity of an RKHS ball: for a reproducing kernel Hilbert space H with kernel k and a sample x_1, ..., x_m, the empirical Rademacher complexity of the ball {f in H : ||f||_H <= B} is at most B * sqrt(sum_{i=1}^m k(x_i, x_i)) / m.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`cauchy_schwarz_finite_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/Columns/FockNormSubstitutionBound.lean#L38), [`cs_norm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GeometricSideEstimates/TraceFormCauchySchwarzCmDatum.lean#L19), [`lintegral_mul_le_sqrt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeesawFubiniTwoLiftsModerateGrowthKernels.lean#L35), [`norm_sum_mul_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/DefiniteCaseCuspFormFibreSlopeGeBound.lean#L167) and 1 more. Descriptions are in the pack.

**B6:** Bochner's theorem: a continuous shift-invariant kernel k(x, y) = psi(x - y) on R^d is positive definite if and only if psi is the Fourier transform of a finite non-negative Borel measure on R^d.

Answer: a special case.

- [`fourier_nonneg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/UnitaryRepFormalDegreeBound.lean#L320) (a special case; judged by both models; not found in the base library by the checks): Let φ be a continuous complex-valued function on the real line that decays exponentially, satisfying |φ(s)| ≤ A e^(−e|s|) for some constants A and e > 0, and assume φ is positive definite in the sense that the double sum of conj(z_i) z_j φ(t_j − t_i) is nonnegative for all finite families of real points and complex coefficients. Then for every real ξ, the Fourier integral of φ at frequency ξ, namely the integral over s of e^(−iξs) φ(s), is a nonnegative real number.
- Lemmas that a proof could use (2): [`density_of_integrable_charFun`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/QuadraticLevelSetDensity.lean#L291), [`exists_measure_of_positive`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/EigenvalueSeparation/AlmostEverywhereEigen/OrthogonalKeepingHolds.lean#L1102). Descriptions are in the pack.

### Approximation by networks

**C1:** Universal approximation theorem: if sigma: R -> R is a continuous non-polynomial activation function, then single-hidden-layer neural networks of the form sum_{i=1}^n c_i sigma(w_i . x + b_i) are dense in C(K) with respect to the uniform norm for every compact set K in R^d.

Answer: no match found.

**C2:** Barron: if the integral of |w| |F(f)(w)| dw is at most C_f, then for any bounded domain and probability measure on it, a single-hidden-layer sigmoidal network with n units achieves L^2 error O(C_f / sqrt(n)), with constants depending on the domain radius.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say what f is: Barron requires f on R^d to have a Fourier representation f(x) = f(0) + ∫(e^{iω·x} − 1) F̃(dω) with ∫|ω||F̃|(dω) ≤ C_f. It also leaves the sigmoid, the output bias term and the actual bound unspecified, so the claim that constants depend only on the radius, not on the dimension or the measure, cannot be checked. A precise statement, proposed by a model: Let f: R^d → R have a Fourier representation f(x) = f(0) + ∫(e^{iω·x} − 1) F̃(dω) with C_f = ∫|ω| |F̃|(dω) < ∞, and let φ be a bounded measurable sigmoid (φ(t) → 1 as t → ∞ and φ(t) → 0 as t → −∞). Then for every r > 0, every probability measure μ on the ball B_r = {|x| ≤ r}, and every n ≥ 1, there exist a_k ∈ R^d and b_k, c_k, c_0 ∈ R such that f_n(x) = Σ_{k=1}^n c_k φ(a_k·x + b_k) + c_0 satisfies ∫_{B_r} (f − f_n)^2 dμ ≤ (2 r C_f)^2 / n. Equivalently, the L^2(μ) error is at most 2 r C_f / √n, independent of d and μ. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`lintegral_weight_fourier_lt_top`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/UnipotentAdelicQuotients/EllipticRegularity/KernDecay.lean#L118). Descriptions are in the pack.

**C3:** Yarotsky: for f in the unit ball of W^{n,infinity}([0,1]^d), there is a ReLU network of depth O(ln(1/epsilon)) with O(epsilon^{-d/n} ln(1/epsilon)) weights that approximates f within epsilon in sup norm.

Answer: no match found.

**C4:** Telgarsky: for every k >= 1 there is a ReLU network with 3k^2+8 layers and 3k^2+12 nodes that cannot be approximated by any ReLU network with at most k layers and fewer than 2^k nodes, with classification error at least 1/64 (on n=4^k points).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement garbles Telgarsky's theorem. The layer and node counts should be 2k^3+8 layers and 3k^3+12 nodes (not 3k^2+…). The 1/64 bound is an L1 approximation error over [0,1]^d, not a classification error on n=4^k unspecified points, so the statement mixes two different results and leaves the point set and labels undefined. A precise statement, proposed by a model: For every integers k>=1 and d>=1 there is a function f:R^d->R computed by a ReLU network with 2k^3+8 layers, 3k^3+12 total nodes and 4+d distinct parameters, such that every ReLU network g with at most k layers and at most 2^k nodes per layer satisfies ∫_{[0,1]^d} |f(x)-g(x)| dx >= 1/64. Not yet confirmed by a person of the field.

**C5:** Park et al. (2021): ReLU networks of width max(d+1, 1) ... specifically width d+1 is minimal for L^1(R^d) density; Kidger-Lyons: width d+n+2 for C(K).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is garbled: it contains an ellipsis and runs two separate results together. It leaves n undefined, does not say what is being approximated or with which activation in the Kidger–Lyons part, and the claim "width d+1 is minimal" does not say whether widths ≤ d fail while d+1 suffices. A precise statement, proposed by a model: (Park, Yun, Lee, Shin 2021) For ReLU networks mapping R^{d_x} to R^{d_y}, the minimal width for density in L^p(R^{d_x}, R^{d_y}), 1 ≤ p < ∞, is exactly max(d_x+1, d_y); for scalar output (d_y = 1) this is d_x + 1, so width d_x+1 suffices and width d_x does not. Separately (Kidger–Lyons 2020): for any continuous nonaffine activation that is continuously differentiable with nonzero derivative at some point, deep networks of width d_x + d_y + 2 are dense in C(K, R^{d_y}) in the uniform norm for every compact K ⊂ R^{d_x}. Not yet confirmed by a person of the field.

**C6:** Kolmogorov-Arnold representation theorem: every continuous function f: [0, 1]^d -> R can be written as f(x_1, ..., x_d) = sum_{q=0}^{2d} Phi_q(sum_{p=1}^d phi_{q, p}(x_p)) for some continuous univariate functions Phi_q and phi_{q, p}.

Answer: no match found.

### Convergence of gradient methods

**D1:** Gradient descent for L-smooth convex functions: if f: R^d -> R is convex and L-smooth with minimizer x*, then gradient descent with constant step size eta <= 1/L satisfies f(x_t) - f(x*) <= ||x_0 - x*||_2^2 / (2 eta t) for all t >= 1.

Answer: no match found.

**D2:** Gradient descent for L-smooth mu-strongly convex functions: if f: R^d -> R is L-smooth and mu-strongly convex with minimizer x*, then gradient descent with step size eta = 2 / (L + mu) satisfies ||x_t - x*||_2 <= ((L - mu) / (L + mu))^t ||x_0 - x*||_2.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`norm_sq_le_eta`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/TendstoRatioPow.lean#L90). Descriptions are in the pack.

**D3:** Nesterov's accelerated gradient method achieves f(x_t) - f(x*) <= 2L||x_0-x*||^2 / (t+1)^2 for suitable parameters, i.e. O(L||x_0-x*||^2/t^2).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says which functions it covers. It omits that f is convex and differentiable with L-Lipschitz gradient (so L is undefined), and that a minimizer x* exists. It also leaves the step size and momentum schedule as unspecified "suitable parameters". A precise statement, proposed by a model: Let f: R^n -> R be convex and differentiable with L-Lipschitz gradient, and let x* be a minimizer. Run Nesterov's accelerated gradient method with step size 1/L and the standard momentum sequence (t_{k+1} = (1+sqrt(1+4t_k^2))/2, t_1 = 1, as in Nesterov 1983 / FISTA). Then its iterates satisfy f(x_t) - f(x*) <= 2L||x_0 - x*||^2/(t+1)^2 for all t >= 1, i.e. the error is O(L||x_0 - x*||^2/t^2). Not yet confirmed by a person of the field.

**D4:** For convex f on a domain of diameter D with E||g||^2 <= G^2, SGD with step eta = D/(G sqrt(t)) and averaged iterate satisfies E[f(x_avg)] - f(x*) <= D G / sqrt(t).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines g. The bound needs g to be an unbiased stochastic subgradient, E[g(x) | x] ∈ ∂f(x), and it needs the iterates projected onto a closed convex domain. It is also unclear whether t is a fixed horizon with constant step η = D/(G√t), or whether the step varies as D/(G√s). The bound DG/√t holds for the fixed-horizon step; a decaying step gives a larger constant. A precise statement, proposed by a model: Let f be convex on a closed convex set X with diameter D (or ‖x_1 − x*‖ ≤ D), and let g(x) be a stochastic oracle with E[g(x) | x] ∈ ∂f(x) and E‖g(x)‖² ≤ G². Run projected SGD, x_{s+1} = Π_X(x_s − η g(x_s)), for t steps with the constant step η = D/(G√t). Then E[f((1/t)∑_{s=1}^t x_s)] − f(x*) ≤ DG/√t. Not yet confirmed by a person of the field.

**D5:** Linear convergence under the Polyak-Lojasiewicz inequality: if f: R^d -> R is L-smooth and satisfies ||grad f(x)||_2^2 >= 2 mu (f(x) - f*) for all x, then gradient descent with step size eta = 1/L satisfies f(x_t) - f* <= (1 - mu / L)^t (f(x_0) - f*).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbol f* is never defined. The intended meaning is the minimum or infimum of f, and the statement needs f to be bounded below, as Karimi et al. assume a nonempty solution set with optimal value f*. The constant mu > 0 is also not stated. With those read in, the bound holds by the standard one-step descent argument. A precise statement, proposed by a model: Let f: R^d -> R be L-smooth (gradient L-Lipschitz) and bounded below, with f* = inf_x f(x) > -infinity. Suppose that for some mu > 0, ||grad f(x)||_2^2 >= 2 mu (f(x) - f*) for all x. Then gradient descent x_{t+1} = x_t - (1/L) grad f(x_t) satisfies f(x_t) - f* <= (1 - mu/L)^t (f(x_0) - f*) for all t >= 0. Not yet confirmed by a person of the field.

**D6:** Gradient descent for L-smooth non-convex functions: if f: R^d -> R is L-smooth and bounded below by f*, then gradient descent with step size eta <= 1/L satisfies min_{0 <= k < t} ||grad f(x_k)||_2^2 <= 2 (f(x_0) - f*) / (eta t).

Answer: no match found.

### Double descent and interpolation

**R1:** Minimum-norm interpolation in the linear and kernel regime: the test risk of ridgeless regression exhibits double descent as the number of parameters passes the sample size.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is too vague to check as a theorem. It names no data model, no asymptotic regime, and no meaning of 'number of parameters' in the kernel setting. Double descent is also not universal: with isotropic Gaussian features and zero noise, the min-norm risk is 0 for p<n and r^2(1-n/p) for p>n, so there is no peak at p=n. A precise statement, proposed by a model: (Hastie, Montanari, Rosset, Tibshirani 2022) Let y = x^T beta + eps with x ~ N(0, I_p), ||beta||^2 = r^2, noise variance sigma^2 > 0, and p/n -> gamma. Then the limiting out-of-sample excess risk of the minimum-l2-norm least-squares interpolator is sigma^2 gamma/(1-gamma) for gamma<1 and r^2(1-1/gamma) + sigma^2/(gamma-1) for gamma>1. This risk diverges as gamma -> 1 and decreases again for gamma>1 when the signal-to-noise ratio is not too large, which is double descent in this model. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`finrank_ker_mulVecLin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/IndefiniteReal/FinitePlaces/ExistsSmulOfMapResidueEqZero.lean#L130), [`finrank_leftKer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CompactnessStatement.lean#L259). Descriptions are in the pack.

### Neural tangent kernel

**R2:** For sufficiently wide networks with suitable initialisation, gradient descent on the squared loss converges to a global minimum and the network stays close to its linearisation, which has a constant kernel (NTK).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It leaves out conditions the cited theorems need: NTK parametrisation, a finite training set whose limiting NTK Gram matrix is positive definite (e.g. no two inputs parallel), a quantitative width requirement, a small enough step size, and the fact that the result holds only with high probability over initialisation. The kernel is also only approximately constant at finite width, not exactly constant. A precise statement, proposed by a model: Take a two-layer ReLU network f(x)=m^{-1/2}∑_{r=1}^m a_r σ(w_rᵀx), with w_r ~ N(0,I) and fixed a_r uniform in {±1}, trained on n unit-norm inputs, no two of which are parallel, so that the limiting NTK Gram matrix H^∞ has least eigenvalue λ_0>0. If the width satisfies m = Ω(n^6/(λ_0^4 δ^3)) and gradient descent on the squared loss uses step size η = O(λ_0/n^2), then with probability at least 1−δ the training loss decays linearly, ‖y−u(k)‖² ≤ (1−ηλ_0/2)^k ‖y−u(0)‖², to a global minimum (zero loss). Throughout training the weights stay within O(n/(√m λ_0 √δ)) of initialisation, and the empirical NTK Gram matrix stays within λ_0/4 of H^∞, so the network remains close to its linearisation. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`norm_le_lin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/Reductions/LieScalar2.lean#L602). Descriptions are in the pack.

### No free lunch

**R3:** For any learning algorithm and sample size m < |X|/2, there is a distribution on which it has error at least 1/8 with probability at least 1/7, while a zero-error hypothesis exists.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not give the setting: binary classification over a domain X with 0-1 loss and labels in {0,1}. It also does not say that the zero-error hypothesis is an arbitrary function f: X→{0,1}; if the zero-error hypothesis had to lie in a fixed restricted class H, the claim would fail, for example when |H|=1. A precise statement, proposed by a model: Let A be any learning algorithm for binary classification with respect to the 0-1 loss over a domain X, and let m be any number smaller than |X|/2. Then there exist a distribution D over X×{0,1} and a function f: X→{0,1} with L_D(f)=0 such that, with probability at least 1/7 over S ~ D^m, L_D(A(S)) ≥ 1/8. Not yet confirmed by a person of the field.

### Fundamental theorem pac

**R4:** A binary class is PAC learnable if and only if it has finite VC dimension, with sample complexity Theta((d + ln(1/delta))/epsilon^2) agnostically.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is essentially the quantitative fundamental theorem of PAC learning, but it leaves things out. The symbol d is never defined (it should be the VC dimension of H), the 0-1 loss is not stated, and it does not say the Theta bound holds for all epsilon, delta in (0,1) with universal constants. It also merges the learnability equivalence with the agnostic rate without separating the realizable case. A precise statement, proposed by a model: Let H be a class of functions from X to {0,1}, under the 0-1 loss. H is PAC learnable (equivalently, agnostic PAC learnable) if and only if its VC dimension d is finite. In that case there are universal constants C1 and C2 such that, for all epsilon, delta in (0,1), the agnostic sample complexity satisfies C1 (d + ln(1/delta))/epsilon^2 <= m_H(epsilon, delta) <= C2 (d + ln(1/delta))/epsilon^2. The realizable sample complexity is between C1 (d + ln(1/delta))/epsilon and C2 (d ln(1/epsilon) + ln(1/delta))/epsilon. Not yet confirmed by a person of the field.

### Dudley entropy integral

**R5:** The empirical Rademacher complexity is bounded by inf over alpha of 4 alpha + 12/sqrt(m) times the integral from alpha to infinity of sqrt(ln N(eps, F, L2)) d eps, linking covering numbers to generalisation.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say that the covering numbers N(eps, F, L2) must be taken in the empirical L2(P_m) metric on the given sample of size m, with norm (1/m sum f(x_i)^2)^{1/2}. Covering numbers in a population L2 norm do not control the empirical Rademacher complexity. The function class F, the sample and m are also left implicit, and the closing phrase 'linking covering numbers to generalisation' is commentary rather than part of a checkable claim. A precise statement, proposed by a model: Let F be a class of real-valued functions and x_1,...,x_m a fixed sample, and let N(eps, F, L2(P_m)) be the eps-covering number of F under the empirical norm ||f||_{P_m} = ((1/m) sum_i f(x_i)^2)^{1/2}. Then the empirical Rademacher complexity satisfies R_hat_m(F) = E_sigma sup_{f in F} (1/m) sum_i sigma_i f(x_i) <= inf_{alpha >= 0} [ 4 alpha + (12/sqrt(m)) ∫_alpha^∞ sqrt(ln N(eps, F, L2(P_m))) d eps ]. The integrand vanishes for eps >= sup_f ||f||_{P_m}, so the upper limit can equivalently be taken as that radius. Not yet confirmed by a person of the field.
