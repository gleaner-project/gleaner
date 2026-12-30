# What the proof holds for image processing and tomography

**In short:** Of the 30 facts on this list, the proof holds a full statement for 1 and a special case for 1. For 14 it holds only general lemmas, and for 14 no match was found. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 1 | 8 |
| only a lemma that a proof of it could use | 14 | 19 |
| no match found | 14 | 2 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Radon transform and tomography | 6 | 0 | 0 | 3 | 3 |
| Sampling and signal representation | 5 | 1 | 1 | 2 | 1 |
| Inverse problems and regularisation | 6 | 0 | 0 | 6 | 0 |
| Variational methods and pdes | 5 | 0 | 0 | 1 | 4 |
| Compressed sensing and sparsity | 3 | 0 | 0 | 1 | 2 |
| Discrete radon inversion | 1 | 0 | 0 | 0 | 1 |
| Convolution theorem | 1 | 0 | 0 | 1 | 0 |
| Singular values of radon | 1 | 0 | 0 | 0 | 1 |
| Proximal splitting convergence | 1 | 0 | 0 | 0 | 1 |
| Nyquist shannon aliasing | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/imaging.needs.json` and `packs/imaging.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. One person of the field (Anas Bedraoui) has read this page and left 30 notes, printed under the items they concern. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+imaging%3A+); the form asks for the same three things.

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

One of the two models named 4 more; they are in `packs/imaging.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| B2 | [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207) | full statement | read against the Lean statement | not found in the base library by the checks | no |
| B2 | [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L80) | special case | both models | not found in the base library by the checks; a model names `Real.tsum_eq_tsum_fourier` in Mathlib as a special case of it (not certified) | no |
| B2 | [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayCountThetaFibreCount.lean#L1085) | special case | both models | not found in the base library by the checks | yes |
| B5 | [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayCountThetaFibreCount.lean#L1085) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | yes |

## Every fact on the list

### Radon transform and tomography

**A1:** Fourier slice theorem: for any integrable function f on R^2, the one-dimensional Fourier transform of its Radon transform R f(theta, s) with respect to s equals the two-dimensional Fourier transform of f evaluated along the ray omega theta.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Specify the same unnormalized angular-frequency Fourier convention in both dimensions; then the slice equality follows by Fubini.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The plain equality holds only for some normalizations of the Fourier transform, such as e^{-2πi x·ξ}, and the statement fixes none. Under Natterer's convention, f^(ξ) = (2π)^{-n/2}∫e^{-ix·ξ}f(x)dx, there is a factor (2π)^{1/2} in R^2. The frequency variable ω and the meaning of θ (a unit vector in S^1) are also not defined. A precise statement, proposed by a model: Let f ∈ L^1(R^2), θ ∈ S^1, and Rf(θ,s) = ∫_{x·θ=s} f. Then Rf(θ,·) ∈ L^1(R) for each θ. With Natterer's normalization f^(ξ) = (2π)^{-n/2}∫e^{-ix·ξ}f(x)dx in each dimension, (Rf(θ,·))^(ω) = (2π)^{1/2} f^(ωθ) for all ω ∈ R. With the convention ∫e^{-2πi x·ξ}f(x)dx, the identity holds with no constant. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`UpperTheory.Reformulated.B.Yzb9.inner_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueSelfDualHaarMeasureInfiniteAdeles.lean#L111), [`fourier_slice_in_x`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/NormDiagonalEntryDilationGeneratorLeOne.lean#L1708). Descriptions are in the pack.

**A2:** For Schwartz f on R^2, f = (1/(4 pi)) R^*( (Rf * F^{-1}|omega|) ) in the convention with e^{-i s omega} (constant depends on Fourier convention; in R^n it is 1/2 (2pi)^{1-n}).

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Specify the full-sphere surface measure and inverse Fourier convention. The ramp is a Fourier multiplier (distributional kernel); using a half-circle changes the coefficient.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The constant 1/(4π) holds only for the non-unitary convention ĝ(ω)=∫g(s)e^{-isω}ds, F^{-1}h=(1/2π)∫h e^{isω}dω, and with R^* integrating over all of S^1. The phrase "the convention with e^{-isω}" does not fix that normalization; a unitary convention changes the factor by √(2π). The remark that the constant is 1/2(2π)^{1-n} in R^n silently needs the filter |ω| to become |ω|^{n-1}. A precise statement, proposed by a model: Let f be Schwartz on R^n, (Rf)(θ,s)=∫_{x·θ=s} f, and (R^*g)(x)=∫_{S^{n-1}} g(θ,x·θ)dθ. Then f = (1/2)(2π)^{1-n} R^* I^{1-n} Rf, where I^{1-n} acts in s as the Fourier multiplier |ω|^{n-1}. For n=2, with ĝ(ω)=∫g(s)e^{-isω}ds, this reads f = (1/(4π)) R^*(Rf *_s F^{-1}|ω|), where F^{-1}|ω| is a tempered distribution. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`_root_.GlobalTheory.fourier_inversion_haar_symm_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/FourierInversionHaarSymmForm.lean#L80). Descriptions are in the pack.

**A3:** Adjointness of the backprojection operator: for Schwartz functions f on R^n and g on S^{n-1} x R, the L^2 inner product of R f and g equals the L^2 inner product of f and the dual Radon transform R^* g.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The backprojection of angularly constant Gaussian projection data need not be in L2. The finite duality pairing is valid; a Hilbert-space adjoint requires domains.

- Lemmas that a proof could use (2): [`eq_adjoint_of_inner`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LevelGroupActionOnAdelicFunctionsEqZeroOfNoLift.lean#L148), [`inner_toLp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CompletedTensorDiscreteSeriesIrreducibleFormalDe.lean#L142). Descriptions are in the pack.

**A4:** Helgason-Ludwig range theorem: a Schwartz function g(theta, s) on S^{n-1} x R is the Radon transform of a Schwartz function on R^n if and only if g(-theta, -s) = g(theta, s) and for each integer k >= 0, the integral of s^k g(theta, s) ds is a homogeneous polynomial of degree k in theta.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The classical scalar hyperplane Radon range conditions are valid for Schwartz functions with smooth angular derivatives and homogeneous polynomial moments.

**A5:** If f is compactly supported and its Radon transform vanishes for all lines with directions in an open set, f need not vanish; uniqueness holds only under extra assumptions (e.g. f analytic or known support/ROI conditions); the limited-angle problem is severely ill-posed and non-unique in general.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Exact continuous limited-angle data are injective for compactly supported L1 objects by Fourier-slice and analytic continuation. Instability is not nonuniqueness; finite-angle or noncompact cases differ.

Note on the sentence above: two stronger models that checked it find it incorrect as written. For compactly supported f the limited-angle data determine f uniquely, so both 'f need not vanish' and 'non-unique in general' are false. Only the severe ill-posedness part is true. By the Fourier slice theorem, R_θ f = 0 for θ in an open set S means \\hat f = 0 on an open cone, and \\hat f is entire by Paley–Wiener, so f = 0. A precise statement, proposed by a model: If f ∈ L^1(R^n) (or a distribution) has compact support and (R f)(θ, s) = 0 for all s ∈ R and all θ in an open subset S of S^{n-1}, then f = 0. Thus limited-angle data determine a compactly supported f uniquely, but the reconstruction problem is severely ill-posed (unstable). Uniqueness can fail without compact support, for example for Schwartz functions whose Fourier transform vanishes on the cone over S. Not yet confirmed by a person of the field.

**A6:** Sobolev continuity of the Radon transform: for any real s and any compactly supported smooth function f on the unit ball of R^n, the H^{s + (n-1)/2}(S^{n-1} x R) norm of R f is bounded above and below by positive constants times the H^s(R^n) norm of f.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): State the weighted Fourier data norm explicitly; the polar-coordinate identity involves |omega|^(n-1). A product-Sobolev norm equivalence needs its own hypotheses.

### Sampling and signal representation

**B1:** Whittaker-Shannon-Kotelnikov sampling theorem: if f in L^2(R^n) has Fourier transform supported in [-pi/h, pi/h]^n, then f is continuous and equals the L^2-convergent series sum over k in Z^n of f(hk) times the product over j of sinc((x_j - h k_j)/h).

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Use the continuous representative and normalized sinc(t)=sin(pi t)/(pi t); the Nyquist-cube expansion converges in L2.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not define 'sinc' or fix the Fourier transform convention, and the claim is true only for one choice of each. It needs the normalized sinc(t) = sin(pi t)/(pi t) and the angular-frequency transform f^(omega) = ∫ f(x) e^{-i omega·x} dx; with the unnormalized sinc sin(t)/t, or with the e^{-2 pi i x·xi} convention (where support in [-pi/h, pi/h]^n means spacing h undersamples), the formula fails. A precise statement, proposed by a model: Let f in L^2(R^n) have Fourier transform f^(omega) = ∫ f(x) e^{-i omega·x} dx supported in [-pi/h, pi/h]^n. Then f agrees a.e. with a continuous function, and f(x) = sum over k in Z^n of f(hk) prod_j sinc((x_j - h k_j)/h), where sinc(t) = sin(pi t)/(pi t). The series converges in L^2 and uniformly. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (6): [`ae_eq_zero_of_fourier_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ThetaLiftDarbouxAdelicSymplectic.lean#L63), [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254), [`integral_Icc_tsum_mul_cexp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/ThetaMetrics/ExistsEventuallyNormRiemannThetaTermLe.lean#L442), [`norm_le_tsum_of_cube_fourierCoeff_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/NormLeTsumOfCubeFourierCoeffLe.lean#L166) and 2 more. Descriptions are in the pack.

**B2:** Poisson summation formula: for any Schwartz function f on R^n and any x in R^n, the sum over k in Z^n of f(x + k) equals the sum over m in Z^n of f_hat(m) exp(2 pi i m . x).

Answer: a full statement.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Specify the cycles-frequency Fourier convention; Schwartz sums converge absolutely. The three published Poisson mappings retain their relation classes; the pinned Mathlib has the one-dimensional result.

- [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207) (a full statement; read against the Lean statement; not found in the base library by the checks): Let f be a continuous complex-valued function on real n-space whose translates by integer lattice points are uniformly dominated on bounded sets by a summable family, and let F be its Fourier transform, assumed to satisfy the summability condition that the sum of the absolute values of F over the integer lattice converges. Then for every real vector u, the sum of f over the translates by lattice points of u equals the sum over lattice points n of exp(2πi n·u) times F(n), which is the Poisson summation formula.
- [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L80) (a special case; judged by both models; not found in the base library by the checks; a model names `Real.tsum_eq_tsum_fourier` in Mathlib as a special case of it (not certified)): Let G be a locally compact, second countable, Hausdorff topological abelian group with Haar measure μ, let Γ be a discrete subgroup with fundamental domain 𝓕 of measure 1, and let B be a pairing of G with itself, continuous in its first argument, symmetric, multiplicative in the first argument, of modulus one, whose characters vanishing on Γ are exactly the elements of Γ, and which separates points. Let f be a continuous, compactly supported function from G to the complex numbers such that the sum over Γ of the absolute values of the integrals of f(x) B(x, γ) against μ is finite. Then the sum over Γ of f(ξ) equals the sum over γ in Γ of the integral of f(x) B(x, γ) with respect to μ (Poisson summation).
- [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayCountThetaFibreCount.lean#L1085) (a special case; judged by both models; not found in the base library by the checks): For any real number s > 0 and any real θ, the sum over all integers m of exp(−s(m+θ)²), viewed as a complex number, equals √(π/s) times the sum over all integers n of exp(−π(π/s)n² − 2πi·θn) (a Poisson-summation identity with a shift θ).
- Lemmas that a proof could use (4): [`UpperTheory.Reformulated.B.Yzb9.fourierInv_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueSelfDualHaarMeasureInfiniteAdeles.lean#L71), [`comb_of_basis`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MembershipProofs/AdelicCharacterRationalDual.lean#L54), [`integral_fourierInv_smul_eq_of_integrable`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticParametrix.lean#L88), [`schwartz_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanCompactSetDensityBoundedStatement.lean#L105). Descriptions are in the pack.

**B3:** Paley-Wiener theorem: an entire function F on C is the Fourier transform of an L^2(R) function supported in [-B, B] if and only if F restricted to R is in L^2(R) and |F(z)| <= C exp(B |z|) for all z in C.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The L2 Paley-Wiener statement is valid with angular-frequency convention and exponential type at most B.

**B4:** Frame reconstruction: if {e_k} is a frame in a Hilbert space H with frame bounds 0 < A <= B < infinity, then the frame operator S f = sum_k <f, e_k> e_k is boundedly invertible and every f in H equals sum_k <f, S^{-1} e_k> e_k.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The frame bound makes the frame operator invertible, and canonical-dual reconstruction converges in Hilbert norm.

- Lemmas that a proof could use (2): [`exists_inverse_of_coercive`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/ArchimedeanGelfandKernels/FriedrichsKernels/AsmKerOne.lean#L1440), [`isSelfAdjoint_of_nonneg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/TraceClass.lean#L33). Descriptions are in the pack.

**B5:** Aliasing identity: for f in L^1(R) cap C(R) with f_hat in L^1(R) and h > 0, the discrete-time Fourier transform sum_{k in Z} f(hk) exp(-2 pi i h k xi) equals (1/h) sum_{m in Z} f_hat(xi + m/h) for almost every xi.

Answer: a special case.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Schwartz regularity gives absolute convergence; for merely integrable continuous data and integrable transform use Fejer convergence or justify ordinary series convergence. The shifted Gaussian mapping remains a special case.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The hypotheses f, f̂ ∈ L^1 and f continuous do not make the left-hand series converge. The periodization (1/h)Σ_m f̂(ξ+m/h) is only an L^1 function on a period interval, and the samples f(hk) are, up to sign and normalization convention, its Fourier coefficients. The Fourier series of an L^1 periodic function can diverge almost everywhere (Kolmogorov), so the a.e. identity can fail; the hypothesis that makes Mallat's version work is missing. A precise statement, proposed by a model: Let f ∈ L^1(R) ∩ C(R), h > 0, and assume in addition a decay condition such as |f(x)| + |f̂(x)| ≤ C(1+|x|)^{-1-ε} for some ε > 0 (or just Σ_k |f(hk)| < ∞, with f̂ ∈ L^1). Then for every ξ (respectively almost every ξ), Σ_{k∈Z} f(hk) e^{-2πihkξ} = (1/h) Σ_{m∈Z} f̂(ξ + m/h), with both series converging absolutely. Not yet confirmed by a person of the field.

- [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayCountThetaFibreCount.lean#L1085) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): For any real number s > 0 and any real θ, the sum over all integers m of exp(−s(m+θ)²), viewed as a complex number, equals √(π/s) times the sum over all integers n of exp(−π(π/s)n² − 2πi·θn) (a Poisson-summation identity with a shift θ).
- Lemmas that a proof could use (2): [`continuous_periodization`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L52), [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207). Descriptions are in the pack.

### Inverse problems and regularisation

**C1:** Picard's theorem: for a compact linear operator K between Hilbert spaces with singular system (sigma_n, u_n, v_n), an element y lies in the range of K if and only if y is orthogonal to ker(K^*) and sum_n |<y, v_n>|^2 / sigma_n^2 < infinity.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The Picard condition holds with positive singular values and orthonormal left/data singular vectors; it constructs the minimum-norm preimage.

- Lemmas that a proof could use (2): [`adjoint_apply_of_orthogonal_ker`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LiftScalarIdentityOffFixedPlaceBaseLevelStatement.lean#L167), [`orth_ker_eq_range_adjoint`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/OrthKerEqRangeAdjoint.lean#L17). Descriptions are in the pack.

**C2:** Ill-posedness of compact operators: if K is a compact linear operator between infinite-dimensional Hilbert spaces whose range is not finite-dimensional, then its Moore-Penrose generalized inverse K^+ is unbounded.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): For a compact infinite-rank operator the positive singular values tend to zero, so the generalized inverse is unbounded.

- Lemmas that a proof could use (3): [`UpperTheory.finiteDimensional_of_compact_near_identity`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/BlockHeckeSlices/CuspidalNormBounds/NearBlo.lean#L327), [`finiteDimensional_of_compact_bdd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/TwistedMultiplicityOne.lean#L291), [`finiteDimensional_of_compact_coercive`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/GlobalProofs/IteratedDerivOneP.lean#L445). Descriptions are in the pack.

**C3:** Tikhonov regularisation convergence: for a bounded linear operator K between Hilbert spaces and noisy data y^delta with ||y^delta - K x^+|| <= delta, the minimizer x_alpha^delta = (K^* K + alpha I)^{-1} K^* y^delta converges to K^+ y as delta -> 0 provided alpha(delta) -> 0 and delta^2 / alpha(delta) -> 0.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Specify exact compatible data y, the minimum-norm solution x+, and the noise bound. The regularized noise amplification is at most delta/(2 sqrt(alpha)).

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines x^+ or y. It also omits the hypothesis that the exact data y lie in D(K^+) = R(K) ⊕ R(K)^⊥, which is needed for K^+ y to make sense. It mixes K x^+ in the noise bound with K^+ y in the limit without saying that x^+ = K^+ y. A precise statement, proposed by a model: Let K: X → Y be a bounded linear operator between Hilbert spaces, let y ∈ D(K^+) with x^+ = K^+ y, and let y^δ satisfy ||y^δ − y|| ≤ δ. If α(δ) → 0 and δ²/α(δ) → 0 as δ → 0, then x_{α(δ)}^δ = (K^*K + α(δ) I)^{-1} K^* y^δ converges to x^+ in X. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`inner_map_sub_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EqZeroOfLeSmall.lean#L33), [`kerProj_isUnit_reg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurableFlagGramNumberNormalizedIndicator.lean#L89), [`kerProj_reg_estimate`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurableFlagGramNumberNormalizedIndicator.lean#L107), [`kerProj_reg_tendsto`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurableFlagGramNumberNormalizedIndicator.lean#L131). Descriptions are in the pack.

**C4:** For bounded K with y in D(K^+), y^delta with ||y^delta - y|| <= delta < ||y^delta||, tau>1, choose alpha with ||K x_alpha^delta - y^delta|| = tau delta; then x_alpha^delta -> K^+ y as delta -> 0 (K with dense range or tau delta in suitable range).

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Discrepancy parameter existence needs ||y_delta|| > tau delta > 0. K=I, y_delta=1.5, delta=1, tau=2 disproves the weaker condition.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The hedge "K with dense range or tau delta in suitable range" is too vague to check. The hypotheses are also misstated: existence of alpha needs tau·delta < ||y^delta||, not delta < ||y^delta||. And for y in D(K^+) but not in R(K) (non-dense range), the residual stays at least about ||Qy|| > 0, so no alpha satisfies the equation for small delta. A precise statement, proposed by a model: Let K: X -> Y be bounded linear between Hilbert spaces, y in R(K), ||y^delta - y|| <= delta, tau >= 1 and tau·delta < ||y^delta||, and x_alpha^delta = (K*K + alpha I)^{-1} K* y^delta. Then there is a unique alpha = alpha(delta) > 0 with ||K x_alpha^delta - y^delta|| = tau·delta, and x_{alpha(delta)}^delta -> K^+ y as delta -> 0. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`kerProj_reg_estimate`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurableFlagGramNumberNormalizedIndicator.lean#L107), [`kerProj_reg_tendsto`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurableFlagGramNumberNormalizedIndicator.lean#L131). Descriptions are in the pack.

**C5:** For bounded K with ||K|| < 1 (or step size in (0, 2/||K||^2)), and y in D(K^+), Landweber iterates from x_0=0 converge to K^+ y.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The stated unit step for ||K||<=1 is safe; oscillation can occur at gamma||K||^2=2, not 1. The minimum-norm solution requires the stated initialization.

- Lemmas that a proof could use (1): [`UpperTheory.V.Z.IntegralApplyAeEq.cptNull`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ScatteringLimits/ConvolutionSpectra/ImportsAlt.lean#L248). Descriptions are in the pack.

**C6:** Holder convergence rates under source conditions: if x^+ = K^+ y lies in the range of (K^* K)^mu for some 0 < mu <= 1, then Tikhonov regularisation with alpha ~ delta^{2/(2 mu + 1)} satisfies ||x_alpha^delta - x^+|| <= C delta^{2 mu / (2 mu + 1)}.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Include the noise bound and source-radius condition; balancing bias alpha^mu and noise delta/sqrt(alpha) yields the stated rate.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The rate and the parameter choice are the standard ones from Engl–Hanke–Neubauer, but the statement never sets up the problem. It does not say K is a bounded linear operator between Hilbert spaces with y in D(K^+). It does not state the noise model ||y^delta − y|| <= delta, which defines delta and without which no bound holds. It also does not define x_alpha^delta as the Tikhonov solution computed from y^delta. A precise statement, proposed by a model: Let K: X → Y be a bounded linear operator between Hilbert spaces, y ∈ D(K^+), and ||y^delta − y|| <= delta, with x_alpha^delta = (K^*K + alpha I)^{-1} K^* y^delta. If x^+ = K^+ y = (K^*K)^mu w for some w ∈ X and 0 < mu <= 1, then the choice alpha ~ (delta/||w||)^{2/(2mu+1)} gives ||x_alpha^delta − x^+|| <= C ||w||^{1/(2mu+1)} delta^{2mu/(2mu+1)}, with C independent of delta and w. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`kerProj_isUnit_reg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurableFlagGramNumberNormalizedIndicator.lean#L89), [`kerProj_reg_estimate`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurableFlagGramNumberNormalizedIndicator.lean#L107), [`norm_sqrt_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/Foundations/IsHilbertSchmidtOfFiniteDimensional.lean#L212). Descriptions are in the pack.

### Variational methods and pdes

**D1:** Existence and uniqueness for Rudin-Osher-Fatemi denoising: for any f in L^2(Omega) on a bounded Lipschitz domain Omega, the functional J(u) = (1/2) ||u - f||_{L^2}^2 + lambda TV(u) with lambda > 0 has a unique minimizer in BV(Omega) cap L^2(Omega).

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The coercive strictly convex quadratic plus convex lower-semicontinuous TV gives existence and uniqueness in L2.

- Lemmas that a proof could use (1): [`memLp_two_and_tendsto_of_cauchy_of_ae_tendsto`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/LevelZeroPairingEqIntegralInnerTopVectors.lean#L188). Descriptions are in the pack.

**D2:** Coarea formula for BV functions: for any u in BV(Omega) on an open set Omega, the total variation TV(u) equals the integral over t in R of the perimeter of the superlevel set {u > t} in Omega.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The BV coarea identity holds with relative perimeter for almost every threshold.

**D3:** Compactness in BV: every bounded sequence in BV(Omega) on a bounded Lipschitz domain Omega has a subsequence that converges strongly in L^1(Omega) and weakly-* in BV(Omega).

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): On bounded Lipschitz domains BV compactness gives an L1-convergent subsequence and weak-* convergence of derivatives.

**D4:** The dual of ROF is min over p with ||p||_inf <= 1 (|p(x)|<=1 a.e.), p in H_0(div), of ||div p + f/lambda||_2^2 up to scaling; u = f + lambda div p at the optimum.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The dual formulation is valid with consistent divergence sign and zero normal trace.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never writes out the ROF functional, so the role of λ is undefined. The claim u = f + λ div p is right only for the normalization min_u TV(u) + (1/(2λ))||u−f||², and is wrong for the common alternative TV(u) + (λ/2)||u−f||². The phrase "up to scaling" is also vague. A precise statement, proposed by a model: For f ∈ L²(Ω), let u minimize TV(u) + (1/(2λ))||u − f||₂² with λ > 0. Let p minimize ||div p + f/λ||₂² over p ∈ H₀(div) (normal trace p·n = 0) with |p(x)| ≤ 1 a.e. Then the minimizer u is unique and u = f + λ div p; that is, u = f − π_{λK}(f) with K = closure{div p : |p| ≤ 1 a.e.}. Not yet confirmed by a person of the field.

**D5:** Maximum principle for Gaussian smoothing: if u solves the heat equation u_t = Delta u on R^n x (0, infinity) with bounded continuous initial data u_0, then inf u_0 <= u(x, t) <= sup u_0 for all x in R^n and t > 0.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The maximum principle on the whole space requires a bounded solution or appropriate growth class. Unrestricted solutions with zero initial data can violate it.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement puts no growth condition on u. The Cauchy problem for the heat equation on R^n is not unique without one, so solutions with bounded initial data can exceed sup u_0. The bound holds only for the Gaussian-convolution solution, or for solutions that satisfy a growth bound. A precise statement, proposed by a model: Let u_0 be bounded and continuous on R^n, and let u in C^{2,1}(R^n x (0,∞)) ∩ C(R^n x [0,∞)) solve u_t = Δu with u(·,0) = u_0. Suppose also that |u(x,t)| <= A e^{a|x|^2} for some constants A, a > 0; this holds in particular if u is the Gaussian convolution Φ(·,t) * u_0. Then inf u_0 <= u(x,t) <= sup u_0 for all x in R^n and t > 0. Not yet confirmed by a person of the field.

### Compressed sensing and sparsity

**E1:** Exact recovery under the Restricted Isometry Property: if a matrix A satisfies the Restricted Isometry Property of order 2s with constant delta_{2s} < sqrt(2) - 1, then every s-sparse vector x is the unique minimizer of ||z||_1 subject to A z = A x.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The stated strict RIP bound is a sufficient condition for exact sparse recovery; it is not claimed sharp.

**E2:** Stable recovery under noisy measurements: if A satisfies the Restricted Isometry Property of order 2s with delta_{2s} < sqrt(2) - 1 and y = A x + e with ||e||_2 <= epsilon, then any minimizer x_hat of ||z||_1 subject to ||A z - y||_2 <= epsilon satisfies ||x_hat - x||_2 <= C_0 ||x - x_s||_1 / sqrt(s) + C_1 epsilon, where x_s is the best s-sparse approximation of x.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The robust recovery estimate holds with the measurement noise bound and best s-term approximation, with constants depending on RIP.

Note on the sentence above: two stronger models that checked it find it imprecise as written. C_0 and C_1 are never defined or quantified. The content of the theorem is that they are constants depending only on delta_{2s}, independent of x, e, s and the dimensions. Without that, the bound can be met trivially by letting the constants depend on x and e. A precise statement, proposed by a model: Let A in R^{m x N} satisfy the RIP of order 2s with delta_{2s} < sqrt(2) - 1, and let y = Ax + e with ||e||_2 <= epsilon. Then any minimizer x_hat of ||z||_1 subject to ||Az - y||_2 <= epsilon satisfies ||x_hat - x||_2 <= C_0 ||x - x_s||_1 / sqrt(s) + C_1 epsilon, where x_s is the best s-term approximation of x and C_0, C_1 > 0 are constants depending only on delta_{2s}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`norm_toLp_eq_sqrt_sum_norm_sq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/RiemannianHaarGaugeVolumeUnitaryGroupEq.lean#L28). Descriptions are in the pack.

**E3:** Null space property characterization: every s-sparse vector x is uniquely recovered as the minimizer of ||z||_1 subject to A z = A x if and only if for every nonzero h in ker(A) and every index set S of size at most s, ||h_S||_1 < ||h_{S^c}||_1.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The nullspace property is necessary and sufficient for uniform exact l1 recovery; violating it supplies competing solutions with identical data.

### Discrete radon inversion

**R1:** Nyquist-type sampling bound: for a function essentially band-limited to radius B, the Radon transform needs about pi B/ ... angular samples ~ B*R to reconstruct; undersampling in angle causes aliasing artifacts.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The stated angular sampling formula is incomplete. For angular trigonometric degree M, 2M+1 equally spaced full-circle samples suffice; general support/bandwidth rules are approximate.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is unfinished and too vague to check. The expression "about pi B/ ..." is incomplete, and R is never defined (it is presumably the radius of the support). The statement also omits the sampling geometry and gives no explicit condition on the angular count or on the detector spacing. A precise statement, proposed by a model: Let f be supported in the disk |x| ≤ ρ and be essentially b-band-limited (its Fourier transform is negligible for |ξ| > b). Use standard parallel-beam sampling of Rf with p equally spaced directions in [0, π) and detector spacing Δs = ρ/q (2q+1 samples per direction). Then accurate reconstruction (e.g., by filtered backprojection) requires Δs ≤ π/b and p ≥ bρ, i.e., about bρ angles and 2bρ/π detector samples. Taking fewer angles produces aliasing artifacts, which appear away from the center of the disk. Not yet confirmed by a person of the field.

### Convolution theorem

**R2:** Fourier transform turns convolution into multiplication, enabling FFT-based filtering and deconvolution.

Answer: only a lemma that a proof of it could use.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): The convolution theorem is valid for integrable functions under consistent Fourier normalization; stable inversion needs additional conditioning.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is a slogan, not a checkable theorem. It does not say which transform (continuous FT, DTFT or DFT) or which convolution is meant, and gives no conditions such as integrability. In particular, for the DFT/FFT the product of transforms corresponds to circular convolution, not linear convolution, so FFT-based filtering needs zero-padding; the 'enabling deconvolution' clause is an application, not part of the theorem. A precise statement, proposed by a model: If f, g ∈ L¹(ℝⁿ), then f*g ∈ L¹ and its Fourier transform satisfies F(f*g) = F(f)·F(g). For length-N sequences, DFT(f ⊛ g) = DFT(f)·DFT(g), where ⊛ is circular convolution modulo N; linear convolution of sequences of lengths M and L is obtained by zero-padding both to N ≥ M+L−1. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`fourier_smulLeftCLM_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L215). Descriptions are in the pack.

### Singular values of radon

**R3:** The singular values of the Radon transform decay like n^{-(d-1)/2}, so inversion loses (d-1)/2 derivatives (mild ill-posedness).

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): For the weighted 2D disk the degree-m singular value scales as (m+1)^(-1/2) with multiplicity m+1; sorted rank j therefore has order j^(-1/4). Distinguish degree from rank.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The index n is not defined, and the spaces are not specified. The bound σ_m ~ m^{-(d-1)/2} holds only for the distinct singular values of R: L^2(unit ball) → L^2(Z, w^{1-d}), whose multiplicities grow like m^{d-1}. If the singular values are listed in decreasing order with multiplicity, they decay only like k^{-(d-1)/(2d)} (k^{-1/4} for d=2), so a literal reading of the statement is false. A precise statement, proposed by a model: For the Radon transform R: L^2(Ω) → L^2(Z, w^{1-d}) on the unit ball Ω ⊂ R^d, the distinct singular values σ_m satisfy σ_m ~ m^{-(d-1)/2}, each with multiplicity of order m^{d-1}. Equivalently, R is smoothing of order (d-1)/2: c‖f‖_{H^s_0(Ω)} ≤ ‖Rf‖_{H^{s+(d-1)/2}(Z)} ≤ C‖f‖_{H^s_0(Ω)}. So inversion is mildly ill-posed and loses (d-1)/2 derivatives. Not yet confirmed by a person of the field.

### Proximal splitting convergence

**R4:** Chambolle-Pock primal-dual and ISTA/FISTA converge for convex composite problems, FISTA with O(1/k^2) rate.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): State convexity, Lipschitz gradient and step conditions; ISTA/FISTA objective rates differ from Chambolle-Pock ergodic saddle-gap rates.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check and bundles two separate results. It gives none of the hypotheses: ISTA/FISTA need a smooth convex term with L-Lipschitz gradient, step 1/L, and an existing minimizer. Chambolle-Pock needs step sizes with τσ‖K‖² < 1. It also does not say that the O(1/k²) rate is for the objective gap F(x_k) − F*, not for the iterates. A precise statement, proposed by a model: Let F = f + g with f convex and differentiable with L-Lipschitz gradient, g proper closed convex, and a minimizer x* existing. Then ISTA with step 1/L gives F(x_k) − F(x*) ≤ L‖x_0 − x*‖²/(2k), and FISTA gives F(x_k) − F(x*) ≤ 2L‖x_0 − x*‖²/(k+1)² (Beck–Teboulle 2009). Separately, for min_x G(x) + F(Kx) with G, F proper closed convex, K linear and bounded, and a saddle point existing, the Chambolle–Pock iteration with θ = 1 and τσ‖K‖² < 1 converges to a saddle point in finite dimensions, with an O(1/N) rate for the partial primal-dual gap of the ergodic averages (Chambolle–Pock 2011). Not yet confirmed by a person of the field.

### Nyquist shannon aliasing

**R5:** Sampling a band-limited function below Nyquist rate folds spectra and loses information.

Answer: no match found.

Note from a reviewer of the field (Anas Bedraoui, 2026-12-29): Below Nyquist the sampling map is noninjective on the entire bandlimited class, not necessarily on every particular narrowband signal.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It does not tie the sampling rate to a stated band limit, it does not say what "folds spectra" means, and "loses information" is false for some individual functions. The zero function and band-pass signals sampled below their Nyquist rate (with suitable spectral support) can still be recovered exactly; the loss holds only for the whole class of functions with the given band limit. A precise statement, proposed by a model: Let f be in L^2(R) with Fourier transform supported in [-π/T0, π/T0], sampled at interval T > T0. The samples f(nT) have discrete-time Fourier transform (1/T) Σ_k f̂(ω − 2kπ/T), so shifted copies of f̂ overlap (aliasing). Consequently the map f ↦ (f(nT))_n is not injective on the space of functions band-limited to [-π/T0, π/T0], and such functions cannot in general be recovered from these samples. Not yet confirmed by a person of the field.
