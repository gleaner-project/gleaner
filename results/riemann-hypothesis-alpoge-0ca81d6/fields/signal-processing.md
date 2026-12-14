# What the proof holds for signal processing and time-frequency analysis

**In short:** Of the 30 facts on this list, the proof holds a full statement for 2 and a special case for 4. For 15 it holds only general lemmas, and for 9 no match was found. On its route, the proof relies on 0 published results that the field uses itself and 3 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 2 | 2 |
| a special case | 4 | 10 |
| only a lemma that a proof of it could use | 15 | 15 |
| no match found | 9 | 3 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Fourier analysis | 6 | 0 | 3 | 2 | 1 |
| Sampling and frames | 5 | 1 | 0 | 3 | 1 |
| Time-frequency and wavelets | 5 | 0 | 0 | 5 | 0 |
| Filtering and spectral estimation | 5 | 0 | 1 | 3 | 1 |
| Compressed sensing and sparsity | 4 | 1 | 0 | 0 | 3 |
| Uncertainty principle sparsity | 1 | 0 | 0 | 1 | 0 |
| Johnson-lindenstrauss rip | 1 | 0 | 0 | 0 | 1 |
| Wavelet multiresolution | 1 | 0 | 0 | 1 | 0 |
| Balian-low theorem | 1 | 0 | 0 | 0 | 1 |
| Gabor frame density | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/signal-processing.needs.json` and `packs/signal-processing.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+signal-processing%3A+); the form asks for the same three things.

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

- **Proved in the proof:** [Schur orthogonality for square-integrable unitary representations of locally compact groups](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/SchurOrthogonalitySquareIntegrable.lean#L14) (Schur). Matrix coefficient orthogonality for group representations underlies generalised Fourier analysis on groups used in time-frequency and wavelet-type transforms. In the proof: a theorem of the proof has exactly this statement; its statement needs 0 definitions of the proof.
- **Proved in the proof:** [Existence of the real metaplectic (Weil) representation of the symplectic group](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/RealMetaplecticRepresentation.lean#L351). The metaplectic representation gives the unitary operators for the fractional Fourier transform and linear canonical transforms used in time-frequency signal analysis. In the proof: a theorem of the proof has exactly this statement; its statement needs 16 definitions of the proof.
- **Proved in the proof:** [Metaplectic representation: existence of a double cover with Weil-type action](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/MetaplecticRepresentation.lean#L94). Fractional Fourier and linear canonical transforms of time-frequency signals are metaplectic representation operators on L^2. In the proof: a theorem of the proof has exactly this statement; its statement needs 4 definitions of the proof.

One of the two models named 21 more; they are in `packs/signal-processing.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| B2 | [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207) | full statement | a stronger model, against the Lean statement | not found in the base library by the checks | no |
| E3 | [`card_le_card_mul_card_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CuspidalCharacterLabelUniqueGLn.lean#L105) | full statement | read against the Lean statement | not found in the base library by the checks | no |
| A1 | [`inv_E`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/PublishedTheorems/SmoothVectorEstimates/ConvergenceEntriesGeneralLinearHolds.lean#L605) | special case | both models | in the base library: follows in a few lines from `Continuous.fourierInv_fourier_eq` (a proof compiled) | yes |
| A1 | [`inversion_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ExistsUnipotentInvariantCompactlySupportedWeight.lean#L306) | special case | both models | not found in the base library by the checks | no |
| A1 | [`schwartz_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanCompactSetDensityBoundedStatement.lean#L105) | special case | both models | not found in the base library by the checks; a model names `FourierPair.fourierInv_fourier_eq` in Mathlib as a more general fact (not certified) | yes |
| A2 | [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | yes |
| A2 | [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | no |
| A3 | [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | yes |
| B2 | [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L80) | special case | a stronger model, against the Lean statement | not found in the base library by the checks; a model names `Real.tsum_eq_tsum_fourier` in Mathlib as a special case of it (not certified) | no |
| B2 | [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayCountThetaFibreCount.lean#L1085) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | yes |
| D4 | [`exists_orth_split`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/FilteredPoleLength/LocalDescentLevels/ExistsSumOfMemSpanImage.lean#L28) | special case | both models | in the base library: follows in a few lines from `Submodule.isCompl_orthogonal` (a proof compiled) | no |

## Every fact on the list

### Fourier analysis

**A1:** If f is in L^1(R) and its Fourier transform f_hat is also in L^1(R), then f(t) = integral_{-infty}^{infty} f_hat(xi) e^{2 pi i xi t} d xi for almost every t in R.

Answer: a special case.

- [`inv_E`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/PublishedTheorems/SmoothVectorEstimates/ConvergenceEntriesGeneralLinearHolds.lean#L605) (a special case; judged by both models; in the base library: follows in a few lines from `Continuous.fourierInv_fourier_eq` (a proof compiled)): Let g be a smooth complex-valued function with compact support on d-dimensional Euclidean space. For any point v, the integral over w of e(⟨w, v⟩) times the integral over z of e(−⟨z, w⟩) g(z) equals g(v), where e(t) denotes exp(2πit). This is the Fourier inversion formula for such functions.
- [`inversion_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ExistsUnipotentInvariantCompactlySupportedWeight.lean#L306) (a special case; judged by both models; not found in the base library by the checks): Let ι be a finite index set and let Φ be a continuous, compactly supported complex-valued function on ℝ^ι whose Fourier transform (with the sign convention using e^(-2πi x·y)) is integrable. Then the inverse Fourier transform of that Fourier transform, evaluated at z, equals Φ(-z).
- [`schwartz_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanCompactSetDensityBoundedStatement.lean#L105) (a special case; judged by both models; not found in the base library by the checks; a model names `FourierPair.fourierInv_fourier_eq` in Mathlib as a more general fact (not certified)): For a complex-valued Schwartz function g on a real inner product space V and any point y in V, the value of g at y equals the integral over V of exp(2πi⟨y, ξ⟩) times the Fourier transform of g evaluated at ξ. This is the Fourier inversion formula for Schwartz functions.
- Lemmas that a proof could use (2): [`UpperTheory.Reformulated.B.Yzb9.fourierInv_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueSelfDualHaarMeasureInfiniteAdeles.lean#L71), [`ae_eq_zero_of_fourier_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ThetaLiftDarbouxAdelicSymplectic.lean#L63). Descriptions are in the pack.

**A2:** The Fourier transform extends uniquely from L^1(R) intersect L^2(R) to a unitary operator on L^2(R), so that ||f||_{L^2} = ||f_hat||_{L^2} for all f in L^2(R).

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The Fourier transform's normalization is never fixed, and the isometry and unitarity claims depend on it. Under the common signal-processing convention f_hat(ω)=∫f(t)e^{-iωt}dt one gets ||f_hat||_2^2 = 2π||f||_2^2, so the extension is not unitary. 'Extends uniquely' should also say it means the unique continuous (bounded) extension. A precise statement, proposed by a model: With the normalization f_hat(ξ)=∫_R f(x)e^{-2πixξ}dx (or (2π)^{-1/2}∫f(x)e^{-ixξ}dx), the Fourier transform restricted to L^1(R)∩L^2(R) is an L^2-isometry onto a dense subspace. It therefore extends uniquely to a bounded operator on L^2(R), and this extension is unitary, so ||f||_{L^2}=||f_hat||_{L^2} for all f in L^2(R). Not yet confirmed by a person of the field.

- [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): For a Schwartz function f from a finite-dimensional real inner product space E to the complex numbers, the L² norm of its Fourier transform equals the L² norm of f itself. In other words, the Fourier transform preserves the L² norm, with respect to Lebesgue measure.
- [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let f be a complex-valued function on the real line that is integrable and square-integrable. Then the squared modulus of its Fourier transform is integrable, and the integral of that squared modulus equals the integral of the squared modulus of f.
- Lemmas that a proof could use (1): [`integral_norm_sq_lemma_4`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IrreducibleCuspidalSmoothModule.lean#L75). Descriptions are in the pack.

**A3:** For any two functions f and g in L^2(R), the inner product <f, g> equals <f_hat, g_hat> in L^2(R), and similarly for sequences in l^2(Z) and their discrete-time Fourier transforms in L^2([0, 1]).

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says how the Fourier transform and the DTFT are normalized. The identity <f,g> = <f_hat,g_hat> holds only for the unitary convention f_hat(ξ) = ∫ f(x) e^{-2πixξ} dx. Under the common convention ∫ f(t) e^{-iωt} dt a factor 1/(2π) appears. The statement also folds two separate facts (Plancherel on R and Parseval for the DTFT) into one. A precise statement, proposed by a model: With f_hat(ξ) = ∫_R f(x) e^{-2πixξ} dx (defined on L^1∩L^2 and extended by continuity to L^2(R)), the Fourier transform is unitary on L^2(R), so <f,g> = <f_hat,g_hat> for all f,g in L^2(R). Likewise, with X(ξ) = Σ_n x_n e^{-2πinξ}, the map from l^2(Z) to L^2([0,1]) is unitary, so Σ_n x_n conj(y_n) = ∫_0^1 X(ξ) conj(Y(ξ)) dξ. Not yet confirmed by a person of the field.

- [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): For a Schwartz function f from a finite-dimensional real inner product space E to the complex numbers, the L² norm of its Fourier transform equals the L² norm of f itself. In other words, the Fourier transform preserves the L² norm, with respect to Lebesgue measure.
- Lemmas that a proof could use (3): [`inner_toLp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/PieriRules/ThetaBesselIsometries/TensorMomentWeighted.lean#L47), [`parseval_integral`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/ConvolutionKernels/TraceKer.lean#L17), [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51). Descriptions are in the pack.

**A4:** If f and g are in L^1(R), then their convolution f * g is in L^1(R) and its Fourier transform satisfies (f * g)_hat(xi) = f_hat(xi) g_hat(xi) for all xi in R.

Answer: no match found.

**A5:** By Paley-Wiener, f in L^2(R) has Fourier transform supported in [-B,B] iff f is (a.e. equal to) an entire function of exponential type at most 2 pi B.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`UpperTheory.Lit.Cusp.fourier_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/RealBands/IntegralCoefEqZero.lean#L178), [`fourier_ae_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L20), [`inversion_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ExistsUnipotentInvariantCompactlySupportedWeight.lean#L306). Descriptions are in the pack.

**A6:** For an integrable function f on R^2, the one-dimensional Fourier transform of its Radon transform at angle theta equals the slice of the two-dimensional Fourier transform of f along the line through the origin at angle theta.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`fourier_slice_in_x`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/NormDiagonalEntryDilationGeneratorLeOne.lean#L1708). Descriptions are in the pack.

### Sampling and frames

**B1:** If f in L^2(R) has Fourier transform supported in [-B, B], then f is uniquely determined by its samples f(n / (2B)) for n in Z, and f(t) = sum_{n=-infty}^{infty} f(n / (2B)) sinc(2B t - n) with convergence in L^2(R) and uniformly on R.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51), [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207), [`tsum_shift_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/DiscreteGroups/PiInvariants/CompactSupportTwists/PiClosT.lean#L101). Descriptions are in the pack.

**B2:** If f and its Fourier transform f_hat satisfy |f(t)| + |f_hat(t)| <= C (1 + |t|)^{-1 - delta} for some C, delta > 0, then sum_{n=-infty}^{infty} f(t + n) = sum_{k=-infty}^{infty} f_hat(k) e^{2 pi i k t} for all t in R.

Answer: a full statement.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement does not assume that f is continuous. The decay bounds only force f to agree almost everywhere with a continuous function. Changing f at a single point leaves f_hat unchanged, so the identity can fail at that point even though it is claimed for all t. A precise statement, proposed by a model: Let f be continuous on R, and suppose |f(t)| + |f_hat(t)| <= C(1+|t|)^{-1-delta} for some C, delta > 0, where f_hat(xi) = ∫ f(x) e^{-2 pi i x xi} dx. Then sum_n f(t+n) = sum_k f_hat(k) e^{2 pi i k t} for every t in R, and both series converge absolutely. Not yet confirmed by a person of the field.

- [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207) (a full statement; a stronger model, against the Lean statement; not found in the base library by the checks): Let f be a continuous complex-valued function on real n-space whose translates by integer lattice points are uniformly dominated on bounded sets by a summable family, and let F be its Fourier transform, assumed to satisfy the summability condition that the sum of the absolute values of F over the integer lattice converges. Then for every real vector u, the sum of f over the translates by lattice points of u equals the sum over lattice points n of exp(2πi n·u) times F(n), which is the Poisson summation formula.
- [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L80) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks; a model names `Real.tsum_eq_tsum_fourier` in Mathlib as a special case of it (not certified)): Let G be a locally compact, second countable, Hausdorff topological abelian group with Haar measure μ, let Γ be a discrete subgroup with fundamental domain 𝓕 of measure 1, and let B be a pairing of G with itself, continuous in its first argument, symmetric, multiplicative in the first argument, of modulus one, whose characters vanishing on Γ are exactly the elements of Γ, and which separates points. Let f be a continuous, compactly supported function from G to the complex numbers such that the sum over Γ of the absolute values of the integrals of f(x) B(x, γ) against μ is finite. Then the sum over Γ of f(ξ) equals the sum over γ in Γ of the integral of f(x) B(x, γ) with respect to μ (Poisson summation).
- [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayCountThetaFibreCount.lean#L1085) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): For any real number s > 0 and any real θ, the sum over all integers m of exp(−s(m+θ)²), viewed as a complex number, equals √(π/s) times the sum over all integers n of exp(−π(π/s)n² − 2πi·θn) (a Poisson-summation identity with a shift θ).
- Lemmas that a proof could use (1): [`schwartz_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanCompactSetDensityBoundedStatement.lean#L105). Descriptions are in the pack.

**B3:** If Lambda is a set of stable sampling for PW_B (band [-B,B]), then its lower Beurling density is at least 2B (Landau).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_bump_fourier`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/RealGaussianTraces/CpowProdOfReal.lean#L95), [`landau_window_contra`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L940). Descriptions are in the pack.

**B4:** If {phi_n} is a frame for a Hilbert space H with frame bounds 0 < A <= B < infty, then the frame operator S f = sum_n <f, phi_n> phi_n is invertible on H, and every f in H admits the reconstruction f = sum_n <f, S^{-1} phi_n> phi_n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`isSelfAdjoint_of_nonneg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/TraceClass.lean#L33), [`subframe_inv_bounds`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/SubframeDetLogGrowth.lean#L40). Descriptions are in the pack.

**B5:** A sequence {phi_n} in a Hilbert space H is a Riesz basis if and only if it is complete in H and there exist constants 0 < A <= B < infty such that A sum |c_n|^2 <= ||sum c_n phi_n||^2 <= B sum |c_n|^2 for all finite sequences {c_n}.

Answer: no match found.

### Time-frequency and wavelets

**C1:** If a Gabor system {e^{2 pi i m b t} g(t - n a)}_{m,n in Z} with a b = 1 forms a Riesz basis for L^2(R), then either t g(t) is not in L^2(R) or xi g_hat(xi) is not in L^2(R).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254), [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51). Descriptions are in the pack.

**C2:** For ||f||_2=1, (int t^2|f|^2 dt)(int xi^2|f_hat|^2 dxi) >= 1/(16 pi^2), with equality iff f(t)=c e^{-a t^2} with a>0 (c complex nonzero).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`UpperTheory.ConvolutionTheory.R2.G.hermite1`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/RealGroupAnalysis/GaussianProducts/HatFock.lean#L227), [`fourier_cexp_neg_pi_mul_norm_sq_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/SummableLatticeExpNegPiMulNormSqDiv.lean#L202), [`fourier_pow_mul_gaussian`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeckeThetaKernelPoissonSummation.lean#L334), [`hermite1_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/RealGroupAnalysis/GaussianProducts/HatFock.lean#L208). Descriptions are in the pack.

**C3:** For any f_1, f_2, g_1, g_2 in L^2(R), the short-time Fourier transforms V_{g_1} f_1 and V_{g_2} f_2 satisfy <V_{g_1} f_1, V_{g_2} f_2>_{L^2(R^2)} = <f_1, f_2>_{L^2(R)} <g_2, g_1>_{L^2(R)}.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254), [`inner_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsEmbeddingSkew.lean#L83), [`inner_toLp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/RealBranch.lean#L190). Descriptions are in the pack.

**C4:** For psi with 0<C_psi=int |psi_hat(xi)|^2/|xi| dxi<infty, f = (1/C_psi) int int W_psi f(a,b) psi_{a,b} da db/a^2 holds weakly in L^2(R), with the integral over a in R\{0} for a two-sided psi_hat.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`_root_.GlobalTheory.fourier_inversion_haar_symm_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/FourierInversionHaarSymmForm.lean#L80), [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254), [`exists_weakIntegral_of_stronglyContinuous`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RowLabOfLayer.lean#L243), [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51) and 1 more. Descriptions are in the pack.

**C5:** For every integer N >= 1, there exists a compactly supported wavelet psi in L^2(R) with N vanishing moments whose dyadic dilations and translations {2^{j/2} psi(2^j t - k)}_{j,k in Z} form an orthonormal basis for L^2(R).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`orth_sum_lemma`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KernelSumBoundUniform.lean#L72). Descriptions are in the pack.

### Filtering and spectral estimation

**D1:** For a WSS process with mean-square continuous autocovariance R, Bochner gives a unique finite non-negative Borel spectral measure on R with R(tau)=int e^{2 pi i xi tau} dmu(xi).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`density_of_integrable_charFun`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/QuadraticLevelSetDensity.lean#L291), [`exists_measure_of_positive`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/EigenvalueSeparation/AlmostEverywhereEigen/OrthogonalKeepingHolds.lean#L1102), [`fourier_nonneg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/UnitaryRepFormalDegreeBound.lean#L320), [`inversion_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ExistsUnipotentInvariantCompactlySupportedWeight.lean#L306). Descriptions are in the pack.

**D2:** A continuous function R: R -> C with R(0) = 1 is positive definite if and only if it is the Fourier transform of a Borel probability measure on R.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`_root_.GlobalTheory.fourier_inversion_haar_symm_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/FourierInversionHaarSymmForm.lean#L80), [`exists_measure_of_positive`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/EigenvalueSeparation/AlmostEverywhereEigen/OrthogonalKeepingHolds.lean#L1102), [`exists_measure_of_positive`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/BochnerTheorem/RMKComplex.lean#L76), [`fourier_nonneg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/UnitaryRepFormalDegreeBound.lean#L320) and 1 more. Descriptions are in the pack.

**D3:** A linear time-invariant system with impulse response h is bounded-input bounded-output stable on L^infty(R) (or l^infty(Z)) if and only if h is in L^1(R) (respectively l^1(Z)).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`H_bd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LintegralLeOfMinor.lean#L212), [`conv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/IdeleGenerators/HolomorphicIrreducibility/HolMul.lean#L402), [`norm_lp_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/EllTraceOfMiddleX.lean#L766), [`norm_tsum_mul_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/EllTraceOfMiddleX.lean#L776) and 2 more. Descriptions are in the pack.

**D4:** The minimum mean-square linear estimator is the orthogonal projection onto span{Y_k}, characterized by the orthogonality condition; it is unique as a random variable, though the coefficients are unique only if the Y_k are linearly independent.

Answer: a special case.

- [`exists_orth_split`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/FilteredPoleLength/LocalDescentLevels/ExistsSumOfMemSpanImage.lean#L28) (a special case; judged by both models; in the base library: follows in a few lines from `Submodule.isCompl_orthogonal` (a proof compiled)): Let V be a real inner product space, let v be a family of vectors indexed by a type ι, and let T be a finite subset of ι. For any vector a in V, there exist a vector w in the span of the vectors v(i) for i in T and a vector z orthogonal to that span such that a = w + z and the squared norm of z is at most the squared norm of a.
- Lemmas that a proof could use (5): [`exists_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LineKroneckerRightMatrixConjTranspose.lean#L88), [`exists_proj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/TypeOrthOfAvTied.lean#L20), [`exists_proj_finset`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/AdmissibleUnitarySemisimple.lean#L60), [`inner_x_P`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/ArithmeticGapBounds/SGapOf.lean#L78) and 1 more. Descriptions are in the pack.

**D5:** Szegő: for real f in L^1 (with Hermitian T_n(f)) and F continuous with compact support, or f in L^infty and F continuous on the closure of the range, (1/n) sum F(lambda_k(T_n(f))) -> (1/2pi) int F(f). Here F must be continuous with suitable growth.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The f ∈ L^∞ case requires F to be continuous on the interval [ess inf f, ess sup f], not just on the closure of the range. The eigenvalues of T_n(f) fill that whole interval, including gaps in the range: for f = ±1 the range is {−1, 1} and F(λ_k) is undefined at eigenvalues in (−1, 1). The closing remark that F must have 'suitable growth' is vague and adds nothing to the two precise cases already given. A precise statement, proposed by a model: Let f be real-valued and 2π-periodic, and let λ_1, …, λ_n be the eigenvalues of the Hermitian Toeplitz matrix T_n(f). If f ∈ L^1(−π, π) and F is continuous with compact support, or if f ∈ L^∞ and F is continuous on [ess inf f, ess sup f], then (1/n) Σ_{k=1}^n F(λ_k) → (1/2π) ∫_{−π}^{π} F(f(θ)) dθ as n → ∞. Not yet confirmed by a person of the field.

### Compressed sensing and sparsity

**E1:** If A has RIP of order 2s with delta_{2s} < sqrt(2)-1, then every s-sparse x is the unique minimizer of ||z||_1 subject to Az=Ax (Candès).

Answer: no match found.

**E2:** A matrix A in R^{m x N} recovers every s-sparse vector x in R^N via l^1 minimization (min ||z||_1 subject to A z = A x) if and only if for every non-zero v in ker(A) and every index set S of size at most s, ||v_S||_1 < ||v_{S^c}||_1.

Answer: no match found.

**E3:** For any non-zero vector x in C^N with discrete Fourier transform x_hat in C^N, the cardinalities of their supports satisfy |supp(x)| |supp(x_hat)| >= N.

Answer: a full statement.

- [`card_le_card_mul_card_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CuspidalCharacterLabelUniqueGLn.lean#L105) (a full statement; read against the Lean statement; not found in the base library by the checks): Let C be a finite abelian group, let S be a finite set of homomorphisms from C to the multiplicative group of nonzero complex numbers, and let c assign a complex coefficient to each homomorphism in S. If the linear combination of these homomorphisms, with coefficients c, is not identically zero on C, then the order of C is at most the product of the size of S and the number of elements z of C at which that combination is nonzero.

**E4:** If a matrix A with unit-norm columns has mutual coherence mu(A) = max_{i != j} |<a_i, a_j>|, then any s-sparse vector x with s < (1 + 1/mu(A)) / 2 is the unique sparsest solution to A z = A x and is uniquely recovered by l^1 minimization.

Answer: no match found.

### Uncertainty principle sparsity

**R1:** Donoho-Stark: a signal concentrated on a set T in time and a set W in frequency to within epsilon needs |T||W| bounded below, and for L^2 functions the constraints bound the concentration.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254), [`integral_norm_restrict_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LpIntegralAePointwiseStatement.lean#L41). Descriptions are in the pack.

### Johnson-lindenstrauss rip

**R2:** Subgaussian random m x N matrices satisfy RIP of order s with high probability when m >= C s log(N/s).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It does not say that the entries are independent, mean zero and unit variance, or that the matrix is scaled by 1/sqrt(m); without that scaling the unscaled matrix cannot satisfy RIP. It also leaves the RIP constant δ, the dependence of C, and the meaning of 'high probability' unspecified, and log(N/s) vanishes at s = N, where it should be log(eN/s). A precise statement, proposed by a model: Let A be an m x N matrix with independent, mean-zero, unit-variance subgaussian entries with parameter c, and let δ, ε ∈ (0,1). There is a constant C depending only on c such that, if m ≥ C δ^{-2} (s ln(eN/s) + ln(2/ε)), then with probability at least 1 − ε the restricted isometry constant of (1/√m)A satisfies δ_s ≤ δ. Not yet confirmed by a person of the field.

### Wavelet multiresolution

**R3:** Multiresolution analysis yields orthonormal wavelets via the scaling function and a conjugate mirror filter satisfying |m_0(w)|^2+|m_0(w+pi)|^2=1.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`exists_adapted`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/PowerSumTraces/EigSummands.lean#L17), [`hasSum_norm_sq_mFourierCoeff_eq_integral_norm_sq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SquareIntegrability/TofTorMkCIsQuotientMap.lean#L132), [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51). Descriptions are in the pack.

### Balian-low theorem

**R4:** A Gabor orthonormal basis or Riesz basis with ab=1 cannot have g well localized in both time and frequency (stated in C1).

Answer: no match found.

### Gabor frame density

**R5:** A Gabor system with window g in L^2 is a frame only if ab<=1; it cannot be a frame if ab>1 (density theorem).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The claim is true, but the symbols a and b are never defined. The statement does not say that the system is the lattice Gabor system {e^{2πimbx} g(x−na)}_{m,n∈Z} with a,b>0, nor that it is a frame for L^2(R) (or L^2(R^d)). A precise statement, proposed by a model: Let g ∈ L^2(R^d) and a,b>0, and let G(g,a,b) = {M_{bm} T_{an} g : m,n ∈ Z^d}, where T_x g(t)=g(t−x) and M_ω g(t)=e^{2πiω·t} g(t). If G(g,a,b) is a frame for L^2(R^d), then ab ≤ 1. Equivalently, for ab>1 no window g makes G(g,a,b) a frame (density theorem). Not yet confirmed by a person of the field.
