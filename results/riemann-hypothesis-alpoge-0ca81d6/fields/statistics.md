# What the proof holds for statistics

**In short:** The proof holds no theorem that states a fact of this list in full or as a special case, when both judging models have to agree. For 20 of the 30 facts it holds general lemmas that a proof of the fact could use, and for 10 no match was found. Candidates that only one of the two models accepted are left off this page, because a single model is wrong too often; they are in the pack, marked. On its route, the proof relies on 2 published results that the field uses itself and 0 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 0 | 6 |
| only a lemma that a proof of it could use | 20 | 19 |
| no match found | 10 | 5 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Point estimation | 5 | 0 | 0 | 3 | 2 |
| Hypothesis testing | 5 | 0 | 0 | 2 | 3 |
| Limit theorems | 5 | 0 | 0 | 4 | 1 |
| Exponential families | 5 | 0 | 0 | 5 | 0 |
| Bayesian inference | 5 | 0 | 0 | 4 | 1 |
| Rao-blackwell strictness | 1 | 0 | 0 | 1 | 0 |
| Basu's theorem | 1 | 0 | 0 | 0 | 1 |
| Wilks, wald, score | 1 | 0 | 0 | 0 | 1 |
| Cramér-wold, slutsky | 1 | 0 | 0 | 1 | 0 |
| Minimax and bayes | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/statistics.needs.json` and `packs/statistics.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+statistics%3A+); the form asks for the same three things.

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

- **A theorem of the proof:** [Literature assumptions imply resolution of singularities in characteristic zero](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean) [theorem on the main line of the proof]. Algebraic statistics and singular model selection (e.g., singular BIC, real log canonical thresholds) rely on resolution of singularities for asymptotics of marginal likelihoods. In the proof: a theorem of the proof, 6 steps from the main theorem; its statement needs 6 definitions of the proof.
- **A theorem of the proof:** [Literature statements imply principalisation with normal crossings in characteristic zero](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean) [theorem on the main line of the proof]. Algebraic statistics uses resolution to normal crossings to compute learning coefficients and asymptotics of marginal likelihoods in singular models (e.g., singular BIC). In the proof: a theorem of the proof, 6 steps from the main theorem; its statement needs 7 definitions of the proof.

One of the two models named 4 more; they are in `packs/statistics.route.jsonl`.

## Facts with a full statement or a special case

None.

## Every fact on the list

### Point estimation

**A1:** Under regularity conditions on a parametric family of densities f(x; theta) allowing differentiation under the integral sign, the variance of any unbiased estimator T(X) of g(theta) is at least [g'(theta)]^2 / I(theta), where I(theta) is the Fisher information.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`hasFDerivAt_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/SiegelWeilProof/HolomorphicContinuation/AnalyticDeterminants/FderivEqZeroOfVanish.lean#L92), [`hasFDerivAt_integral_of_continuous_fderiv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/CompactAverageSchwartzProjectionMemAdelicSchwartStatement.lean#L65), [`hasFDerivAt_integral_smul_param`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/SchwartzVanishingDecomposition.lean#L29), [`hasFDerivAt_integral_smul_param`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/CuspDiscreteDecompositionOfDecay.lean#L61) and 1 more. Descriptions are in the pack.

**A2:** If T(X) is a sufficient statistic for theta and U(X) is an unbiased estimator of g(theta) with finite variance, then the conditional expectation E[U(X) | T(X)] is an unbiased estimator of g(theta) with variance less than or equal to Var(U(X)).

Answer: no match found.

**A3:** If T is complete sufficient and g(theta) has an unbiased estimator U with finite variance, then E[U|T] is the unique UMVUE of g(theta) (Lehmann-Scheffé).

Answer: no match found.

**A4:** In a linear model Y = X beta + epsilon where E[epsilon] = 0, Cov(epsilon) = sigma^2 I, and X has full column rank, the ordinary least squares estimator of c^T beta has the minimum variance among all linear unbiased estimators.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`inv_form_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CuspFormBoundGoodPointsExtendsAllPoints.lean#L195), [`quad_inv_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/SupBoundCountLattice.lean#L205), [`real_cs`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/PartitionUnitySmooth/SPUOf.lean#L966). Descriptions are in the pack.

**A5:** Under regularity conditions on an i.i.d. parametric model f(x; theta) including identifiability, smoothness, and positive Fisher information I(theta_0), the maximum likelihood estimator theta_hat_n is consistent and sqrt(n)(theta_hat_n - theta_0) converges in distribution to N(0, I(theta_0)^(-1)).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`parameter_smooth_lemma_2`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutSHSliceFamGood.lean#L427), [`tendsto_minv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/ChartQContinuousAtAndLocalSolution.lean#L96). Descriptions are in the pack.

### Hypothesis testing

**B1:** Neyman-Pearson: a likelihood ratio test with size exactly alpha (rejecting when ratio > k, accepting when < k, randomizing on the boundary if needed) is most powerful among all tests of level at most alpha.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says the setting is a simple null P0 versus a simple alternative P1, and it never defines "ratio" as p1(x)/p0(x). For composite hypotheses the "likelihood ratio" is not defined, so the lemma cannot be applied as written. A precise statement, proposed by a model: Let P0 and P1 have densities p0 and p1 with respect to a common measure, and test H0: P0 against the simple alternative H1: P1. Any test φ with E_{P0}φ = α and, for some constant k ≥ 0, φ(x) = 1 when p1(x) > k p0(x) and φ(x) = 0 when p1(x) < k p0(x) (any value on the boundary) is most powerful among all tests with E_{P0}φ ≤ α. Such a test exists for every α in [0,1]. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`lintegral_density`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/ProductMomentBoundDensityMassOne.lean#L14). Descriptions are in the pack.

**B2:** For a family of densities with a monotone likelihood ratio in a statistic T(X), the test that rejects H0: theta <= theta_0 in favor of H1: theta > theta_0 when T(X) > c (with randomization at c if needed) is uniformly most powerful at its size.

Answer: no match found.

**B3:** Under regularity conditions on a nested parametric model, if the true parameter lies in the null hypothesis of dimension r within a full parameter space of dimension p, then twice the log-likelihood ratio statistic converges in distribution to chi-squared with p - r degrees of freedom.

Answer: no match found.

**B4:** If X_1, ..., X_n are i.i.d. N(mu, sigma^2), then sqrt(n)(X_bar - mu) / S, where X_bar is the sample mean and S^2 is the sample variance with denominator n - 1, follows a Student's t-distribution with n - 1 degrees of freedom.

Answer: no match found.

**B5:** Cochran's theorem: if Z ~ N(0, I_n), Z^T Z = sum Z^T A_i Z and the ranks of the symmetric A_i sum to n, then the forms are independent and each is chi-squared with rank(A_i) degrees of freedom.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`finrank_split`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/DualLattices/ElementaryDivisorStatement.lean#L425), [`q_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GaussSumModulusOfLattice.lean#L182), [`quad_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/ExistsTestFunctionOfFockVacuumThetaFunction.lean#L75), [`sum_finrank`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/DualLattices/FrobeniusOfGroupDivisorsRank.lean#L1320). Descriptions are in the pack.

### Limit theorems

**C1:** If X_1, X_2, ... are i.i.d. random variables, then the sample mean (X_1 + ... + X_n) / n converges almost surely to a finite constant mu if and only if E[|X_1|] < infinity, in which case mu = E[X_1].

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`fatou_real`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/MixedIntegralTendstoOffDivisor.lean#L303). Descriptions are in the pack.

**C2:** If X_1, X_2, ... are i.i.d. random variables with finite mean mu and finite positive variance sigma^2, then sqrt(n)(X_bar_n - mu) / sigma converges in distribution to the standard normal distribution N(0, 1).

Answer: no match found.

**C3:** If X_n converges in distribution to X and Y_n converges in probability to a constant c, then X_n + Y_n converges in distribution to X + c and X_n Y_n converges in distribution to c X.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`tendstoUniformlyOn_add_small`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/RegularizationGlueC2Explicit.lean#L31). Descriptions are in the pack.

**C4:** If sqrt(n)(X_n - theta) converges in distribution to N(0, Sigma) and g is differentiable at theta with Jacobian Dg(theta), then sqrt(n)(g(X_n) - g(theta)) converges in distribution to N(0, Dg(theta) Sigma Dg(theta)^T).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`blow_pt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ContinuousFamF.lean#L613). Descriptions are in the pack.

**C5:** For i.i.d. real-valued random variables X_1, ..., X_n with cumulative distribution function F, the empirical distribution function F_n converges uniformly to F almost surely, meaning sup_x |F_n(x) - F(x)| converges to 0 almost surely.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`oc_tuo`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/LocalLeviPshRegularization.lean#L452), [`tuo_of_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CompactlySupportedBanachModel.lean#L526). Descriptions are in the pack.

### Exponential families

**D1:** In a natural exponential family with density h(x) exp(eta^T T(x) - A(eta)), if eta is in the interior of the natural parameter space, then A(eta) is infinitely differentiable, E[T(X)] = grad A(eta), and Cov(T(X)) = Hess A(eta).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`contDiff_integral_density`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KFiniteL2SmoothRepresentative.lean#L460), [`contDiff_of_analytic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/NormalizedVectorTranslatesPrimeOrderIntegral.lean#L1150), [`contDiff_of_partials`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SobolevBoundedThetaFormMatrixCoeffSmooth.lean#L176), [`contDiff_param_integral`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/ConvolutionSmoothL2.lean#L207). Descriptions are in the pack.

**D2:** In a full-rank natural exponential family with density h(x) exp(eta^T T(x) - A(eta)), if the natural parameter space contains a non-empty open set, then T(X) is a complete sufficient statistic for eta.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`complex_ae_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/FrameEstimates/FourierInj.lean#L103), [`real_ae_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/FrameEstimates/FourierInj.lean#L39), [`real_case`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/SetIntegralPreimageEqZero.lean#L35), [`real_case`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/RealGroupAnalysis/GaussianProducts/CharZero.lean#L94). Descriptions are in the pack.

**D3:** Fisher-Neyman factorization: for a dominated family, T is sufficient iff f(x;theta) = g(T(x);theta) h(x) a.e. with nonnegative g, h.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`factor_meas`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/RankOneEmbeddings.lean#L89), [`pi_withDensity`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/InfiniteGLHaarMeasureEqPiLocal.lean#L52). Descriptions are in the pack.

**D4:** Pitman-Koopman-Darmois: for i.i.d. samples with support not depending on theta, if a sufficient statistic of bounded dimension exists for all sample sizes n, and regularity (e.g. differentiability) holds, the family is exponential.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The phrase "regularity (e.g. differentiability) holds" does not say what must be regular, and the theorem depends entirely on that condition. Without continuity or smoothness of the sufficient statistic and of the density, it fails. A measurable bijection from R^n to R makes the whole sample a one-dimensional sufficient statistic for any family, and discrete families likewise admit one-dimensional sufficient statistics. A precise statement, proposed by a model: Let X_1,...,X_n be i.i.d. with Lebesgue density f(x;θ) on an interval of R that does not depend on θ, with f positive and continuously differentiable in x on that support. Suppose that for every n (or for some n ≥ k+1) there is a sufficient statistic T_n: R^n → R^k that is continuously differentiable (or continuous) and has fixed dimension k < n. Then f(x;θ) = h(x) c(θ) exp(Σ_{j≤k} η_j(θ) t_j(x)), i.e. the family is a k-parameter exponential family. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`contDiff_integral_density`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KFiniteL2SmoothRepresentative.lean#L460). Descriptions are in the pack.

**D5:** For a natural exponential family, the log-likelihood function is concave in the natural parameter eta, and strictly concave if the family is minimal.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`jensen_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSemisimpleRepresentationTprodChevalley.lean#L1188), [`logSumExp_lower`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/CasimirCoefficients/DecALogLower.lean#L55), [`lse_convexOn`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/FormalDegree/FiPmatEqFiOneSmulPmat.lean#L45). Descriptions are in the pack.

### Bayesian inference

**E1:** Given a prior density pi(theta) and a likelihood f(x | theta), if the marginal density m(x) = integral f(x | theta) pi(theta) d theta is positive and finite, then the posterior density is pi(theta | x) = f(x | theta) pi(theta) / m(x).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`integrable_of_lintegral_eq_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsHeightLeTwoMulQuotHeight.lean#L587), [`lintegral_density`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/ProductMomentBoundDensityMassOne.lean#L14). Descriptions are in the pack.

**E2:** Under regularity conditions on a smooth, identifiable parametric model and a prior with positive continuous density at the true parameter theta_0, the posterior distribution converges in total variation distance to N(theta_hat_n, (n I(theta_0))^(-1)) in probability.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the Bernstein–von Mises theorem, but the statement leaves the hypotheses as unspecified "regularity conditions" and never defines theta_hat_n (it must be an efficient estimator such as the MLE) or I(theta_0) (the Fisher information, which must be nonsingular). It also leaves out the requirement that theta_0 be an interior point of the parameter space. A precise statement, proposed by a model: Let X_1,...,X_n be i.i.d. from a model {P_theta: theta in Theta ⊂ R^k} that is differentiable in quadratic mean at an interior point theta_0, with nonsingular Fisher information I(theta_0). Suppose that for every epsilon>0 there are tests phi_n with P_{theta_0}^n phi_n → 0 and sup_{||theta-theta_0||≥epsilon} P_theta^n(1-phi_n) → 0, and that the prior has a density continuous and positive in a neighborhood of theta_0. Then for any efficient estimator theta_hat_n (e.g. a consistent, asymptotically efficient MLE), the total variation distance between the posterior and N(theta_hat_n, (n I(theta_0))^{-1}) tends to 0 in P_{theta_0}-probability. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`integral_eq_of_sqrt_cauchy`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/DiscreteGroupWaves/IntegralEqOfSqrtCauchy.lean#L111). Descriptions are in the pack.

**E3:** Doob's theorem: for a prior pi and identifiable model on a nice (Polish) parameter space, the posterior is consistent at pi-almost every parameter value.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out hypotheses the theorem relies on. It does not say the observations are i.i.d. from P_θ, it does not require the sample space to be standard Borel, and it does not require θ ↦ P_θ(A) to be measurable. The word "nice" is vague, and "consistent" is not specified (the theorem gives strong consistency for the weak topology on Θ). A precise statement, proposed by a model: Let (𝔛, 𝒳) be a standard Borel sample space and Θ a Borel subset of a Polish space. Let θ ↦ P_θ(A) be Borel measurable for every A ∈ 𝒳, and let θ ↦ P_θ be one-to-one. Then for every prior Π on Θ, with X_1, …, X_n | θ i.i.d. P_θ and θ ~ Π, the posterior Π(· | X_1, …, X_n) is strongly consistent at θ for Π-almost every θ. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`exists_ae_cons`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HeightProofs/AemeasurableFinsumSection.lean#L112), [`polish_of_lcsc`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/LintegralMulRightOfMem.lean#L19), [`polish_of_lcsc`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/TopoPolish.lean#L18). Descriptions are in the pack.

**E4:** For a natural exponential family f(x | eta) = h(x) exp(eta^T T(x) - A(eta)), the family of priors proportional to exp(eta^T tau_0 - n_0 A(eta)) is conjugate, meaning the posterior belongs to the same family with updated hyperparameters tau_0 + sum T(x_i) and n_0 + n.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never introduces x_1, ..., x_n or n; the update rule holds only if these are an i.i.d. sample from f(x | eta). It also omits the conditions on (tau_0, n_0) under which these priors are proper, namely n_0 > 0 and tau_0/n_0 in the interior of the convex hull of the support of T, which Robert states. A precise statement, proposed by a model: Let x_1, ..., x_n be i.i.d. from the exponential family f(x | eta) = h(x) exp(eta^T T(x) - A(eta)), with natural parameter space N. The priors pi(eta | tau_0, n_0) proportional to exp(eta^T tau_0 - n_0 A(eta)) on N form a conjugate family: the posterior is pi(eta | tau_0 + sum_{i=1}^n T(x_i), n_0 + n). These priors are proper when n_0 > 0 and tau_0/n_0 lies in the interior of the convex hull of the support of T, and properness is then preserved by the update. Not yet confirmed by a person of the field.

**E5:** Under strictly convex loss, a Bayes estimator that is unique (a.s. under the marginal) is admissible; the proof needs finite Bayes risk.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Uniqueness only almost surely under the marginal distribution is not enough. If the marginal does not dominate every P_θ, a Bayes estimator can be changed on a set that is null under the marginal but not null under some P_θ, and the changed version can dominate it. The finite Bayes risk hypothesis is also only mentioned as a remark about the proof instead of being stated as an assumption. A precise statement, proposed by a model: If, for a given prior, the Bayes estimator δ_Λ has finite Bayes risk and is unique, then δ_Λ is admissible (Lehmann–Casella Thm 5.2.4). Here unique means any other Bayes estimator agrees with δ_Λ except on a set N with P_θ(N)=0 for all θ. Under strictly convex loss with finite Bayes risk the Bayes estimator is unique a.s. under the marginal, and this gives admissibility when the marginal-null sets are P_θ-null for every θ, for example when the P_θ are mutually absolutely continuous. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`integral_le_of_ae_le_affine`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/IntegralLeOfAeLeAffine.lean#L42). Descriptions are in the pack.

### Rao-blackwell strictness

**R1:** Under strictly convex loss, Rao-Blackwellization strictly improves any non-function-of-T estimator.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement never says what T is. It must be a sufficient statistic; otherwise E[δ|T] can depend on θ and is not an estimator. The strict improvement also needs δ to have finite risk: if both risks are infinite, the strict inequality fails. A precise statement, proposed by a model: Let T be sufficient for the family {P_θ}, let δ be an estimator with E_θ|δ| < ∞ and finite risk R(θ,δ), and let L(θ,d) be strictly convex in d. Then η(T) = E[δ(X)|T] satisfies R(θ,η) < R(θ,δ) unless δ(X) = η(T) with P_θ-probability 1. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`jensen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ArithHilbertSamuelSmallSectionsChangeOfMetric.lean#L461), [`sel_exists`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThickFrames/topsGroup.lean#L986). Descriptions are in the pack.

### Basu's theorem

**R2:** A complete sufficient statistic is independent of every ancillary statistic.

Answer: no match found.

### Wilks, wald, score

**R3:** Wald and score tests are asymptotically equivalent to the LRT, with chi-squared limits under the null.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement gives none of the hypotheses the result needs: a regular parametric model (e.g., differentiable in quadratic mean with nonsingular Fisher information), an interior true parameter, a smooth null hypothesis, and consistent estimators. It also leaves the degrees of freedom of the chi-squared limit and the meaning of 'asymptotically equivalent' unspecified. When regularity fails, for example with a parameter on the boundary, the limits are mixtures of chi-squared distributions instead. A precise statement, proposed by a model: Let X_1,...,X_n be i.i.d. from a model {P_θ: θ ∈ Θ ⊂ R^k} that is differentiable in quadratic mean at an interior point θ_0 with nonsingular Fisher information, and consider testing H_0: θ ∈ Θ_0, where Θ_0 is a smooth (locally linear) submanifold of dimension k−r containing θ_0, using consistent (restricted and unrestricted) MLEs. Then under θ_0 the likelihood-ratio, Wald and score statistics differ by o_P(1), and each converges in distribution to χ²_r, where r = k − dim Θ_0. Not yet confirmed by a person of the field.

### Cramér-wold, slutsky

**R4:** Convergence in distribution of random vectors follows from convergence of all linear combinations (Cramér-Wold device).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say what mode of convergence the linear combinations satisfy or what their limits are, so it cannot be checked as written. The Cramér–Wold device requires that t·X_n converge in distribution to t·X for every t in R^k, for one fixed random vector X; the conclusion is then X_n ⇒ X. A precise statement, proposed by a model: Let X_n and X be random vectors in R^k. Then X_n ⇒ X (convergence in distribution) if and only if t·X_n ⇒ t·X for every t ∈ R^k (Cramér–Wold device). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`clm_apply_eq_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/ComplexAnalyticSets/PChangeOfVariablesDegree.lean#L258). Descriptions are in the pack.

### Minimax and bayes

**R5:** A Bayes estimator with constant risk is minimax; the Stein phenomenon shows the sample mean is inadmissible in dimension at least 3.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement joins two unrelated facts. The second, Stein's inadmissibility result, is given without its hypotheses: a single observation (or the mean of observations) from N_p(θ, σ²I) with known covariance, under sum-of-squared-error loss, with p ≥ 3. The first fact also needs 'Bayes' to mean Bayes with respect to a proper prior. A precise statement, proposed by a model: (1) If δ is the Bayes estimator with respect to a proper prior Λ and the risk R(θ, δ) is constant in θ, then δ is minimax. (2) Separately: if X ~ N_p(θ, I) and the loss is squared error ||d − θ||², then for p ≥ 3 the estimator X is inadmissible, being dominated for example by the James–Stein estimator (1 − (p−2)/||X||²)X. Not yet confirmed by a person of the field.
