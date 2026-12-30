# What the proof holds for optics and wave physics

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 1. For 20 it holds only general lemmas, and for 9 no match was found. On its route, the proof relies on 4 published results that the field uses itself and 2 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 1 | 10 |
| only a lemma that a proof of it could use | 20 | 19 |
| no match found | 9 | 1 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Fourier optics | 5 | 0 | 1 | 3 | 1 |
| Diffraction and propagation | 5 | 0 | 0 | 4 | 1 |
| Coherence theory | 5 | 0 | 0 | 4 | 1 |
| Geometric optics | 5 | 0 | 0 | 1 | 4 |
| Polarization and electromagnetism | 5 | 0 | 0 | 3 | 2 |
| Angular spectrum transfer function | 1 | 0 | 0 | 1 | 0 |
| Fourier transform of lens | 1 | 0 | 0 | 1 | 0 |
| Rayleigh-sommerfeld diffraction | 1 | 0 | 0 | 1 | 0 |
| Uncertainty and gaussian beams | 1 | 0 | 0 | 1 | 0 |
| Optical transfer function | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/optics.needs.json` and `packs/optics.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+optics%3A+); the form asks for the same three things.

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

- **A definition:** [inUJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/RealPlaceAnalysis/Complexify.lean#L12) [definition that the proof introduces]. SU(1,1) interferometers and parametric amplifiers are described by matrices preserving an indefinite Hermitian form. In the proof: a definition of the proof that 5,484 declarations need; its statement needs 1 definitions of the proof.
- **A definition:** [UJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/RealPlaceAnalysis/Complexify.lean#L44) [definition that the proof introduces]. Transfer matrices of lossless optical systems and parametric amplifiers lie in the pseudo-unitary group U(1,1). In the proof: a definition of the proof that 3,603 declarations need; its statement needs 2 definitions of the proof.
- **A definition:** [UJset](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SharpRestriction/CuspSpanNormBounds/RelevantZeroGramTerms.lean#L70) [definition that the proof introduces]. Linear amplifiers and two-mode squeezing in quantum optics are described by U(1,1)/U(n,n) matrices. In the proof: a definition of the proof that 1,640 declarations need; its statement needs 2 definitions of the proof.
- **A definition:** [mob](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/Definitions/Foundations/ExpUpper.lean#L17) [definition that the proof introduces]. The ABCD law transforms the complex Gaussian beam parameter q by the Möbius map (Aq+B)/(Cq+D). In the proof: a definition of the proof that 1,291 declarations need; its statement needs 2 definitions of the proof.

About objects the field works with, named by both models:

- **Proved in the proof:** [Existence of the real metaplectic (Weil) representation of the symplectic group](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/RealMetaplecticRepresentation.lean#L351). Metaplectic operators implement linear canonical (ABCD/Collins) transformations of wave fields, so the representation underlies Fresnel and lens propagation in Fourier optics. In the proof: a theorem of the proof has exactly this statement; its statement needs 16 definitions of the proof.
- **Proved in the proof:** [Metaplectic representation: existence of a double cover with Weil-type action](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/MetaplecticRepresentation.lean#L94). Fresnel propagation and graded-index optical systems act through metaplectic unitaries realising symplectic ray transforms on wave fields. In the proof: a theorem of the proof has exactly this statement; its statement needs 4 definitions of the proof.

One of the two models named 15 more; they are in `packs/optics.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| A2 | [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |
| A2 | [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | no |

## Every fact on the list

### Fourier optics

**A1:** For two integrable functions f and g on R^2, the 2D Fourier transform of their convolution f * g equals the pointwise product of their 2D Fourier transforms F(f) and F(g).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`fourier_smulLeftCLM_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L215). Descriptions are in the pack.

**A2:** For any square-integrable complex optical field u in L^2(R^2), the L^2 norm of u equals the L^2 norm of its 2D Fourier transform U, up to the normalization constant of the transform.

Answer: a special case.

- [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let E be a finite-dimensional real inner product space equipped with its Borel σ-algebra and volume measure. For every complex-valued Schwartz function f on E, the Fourier transform of f has the same L² norm as f.
- [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let f be a complex-valued function on the real line that is both integrable and square-integrable with respect to Lebesgue measure. Then the squared modulus of its Fourier transform is integrable, and its integral equals the integral of |f|².
- Lemmas that a proof could use (2): [`fourier_ae_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L20), [`integral_inner_of_isometric`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/PieriRules/ThetaBesselIsometries/IsometricBesselSideBoundStatement.lean#L39). Descriptions are in the pack.

**A3:** A field in L^2(R^2) whose Fourier transform is supported in [-B_x,B_x]x[-B_y,B_y] is determined by, and reconstructed via sinc interpolation from, samples with spacings at most 1/(2B_x) and 1/(2B_y) (Nyquist-Shannon), where B is a bandwidth in cycles per unit length.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`inversion_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ExistsUnipotentInvariantCompactlySupportedWeight.lean#L306). Descriptions are in the pack.

**A4:** In the Fraunhofer regime (z much larger than the aperture size squared over lambda, i.e. Fresnel number much less than 1), the diffracted field is proportional to the Fourier transform of t at frequencies x'/(lambda z), y'/(lambda z), times a quadratic phase factor.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbol t is never defined. The statement also leaves out the illumination assumption that makes the Fourier transform of t, rather than of the field leaving the aperture, the right object: a unit-amplitude plane wave at normal incidence. It also omits the paraxial (Fresnel) approximation for the observation point (x', y') on which the result rests. A precise statement, proposed by a model: Let the aperture be illuminated by a unit-amplitude plane wave at normal incidence, so the field just past the aperture is U(ξ,η) = t(ξ,η), where t is the amplitude transmittance. In the paraxial (Fresnel) approximation and the Fraunhofer regime z ≫ k(ξ²+η²)_max/2 (Fresnel number ≪ 1), the field at (x', y') in the plane at distance z is U(x',y') = [e^{ikz} e^{ik(x'²+y'²)/(2z)}/(iλz)] · T(x'/(λz), y'/(λz)), where T is the 2D Fourier transform of t. For general illumination, replace t by the full field U(ξ,η) just past the aperture. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`fourier_comp_smul_of_pos`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IdealCharacterLSeriesContinuation.lean#L349), [`gl_fourier_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/FlagUnipotentLattices/MinkowskiFactorialBounds/IntegrableOnIoiTruncatedPowerMoment.lean#L34), [`hermite1_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/RealGroupAnalysis/GaussianProducts/HatFock.lean#L208). Descriptions are in the pack.

**A5:** For two complementary planar screens whose aperture transmittance functions sum to 1 everywhere, the sum of the diffracted scalar fields behind the two screens equals the unobstructed incident field.

Answer: no match found.

### Diffraction and propagation

**B1:** A solution of the Helmholtz equation in z>0 with a suitable radiation condition and boundary data u(x,y,0) is given by the angular spectrum: a superposition of propagating waves (kx^2+ky^2<k^2) and evanescent waves (kx^2+ky^2>k^2) decaying in +z.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`_root_.GlobalTheory.fourier_inversion_haar_symm_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/FourierInversionHaarSymmForm.lean#L80), [`inversion_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ExistsUnipotentInvariantCompactlySupportedWeight.lean#L306). Descriptions are in the pack.

**B2:** If u satisfies the homogeneous Helmholtz equation in a bounded domain D with smooth boundary, then the value of u at any interior point of D is given by a surface integral over the boundary of D involving u, its normal derivative, and the free-space Green's function.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is the Helmholtz–Kirchhoff integral theorem, but it never gives the integral, so it cannot be checked. It also omits the regularity hypothesis (u ∈ C² in D, with u and its first derivatives continuous up to the boundary) and does not specify the Green's function or the wavenumber. A precise statement, proposed by a model: Let D be a bounded domain with smooth boundary S and outward unit normal n, and let u ∈ C²(D) ∩ C¹(D̄) satisfy ∇²u + k²u = 0 in D. Then for every P ∈ D, u(P) = (1/4π) ∬_S [(e^{iks}/s) ∂u/∂n − u ∂/∂n(e^{iks}/s)] dS, where s is the distance from P to the integration point (equivalently, with G = e^{iks}/(4πs), u(P) = ∬_S [G ∂u/∂n − u ∂G/∂n] dS). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`green_at`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/AnalyticForms/PlurisubharmonicFunctions/LeviOneEqLaplacianThm.lean#L272), [`integral_partial_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ArchimedeanSchwartz/ArchimedeanDerivatives/IntegralHWMul.lean#L143). Descriptions are in the pack.

**B3:** A solution u to the exterior Helmholtz equation (nabla^2 + k^2) u = f with compactly supported source f in R^3 is unique if u satisfies the Sommerfeld radiation condition lim_{r -> infinity} r (du/dr - i k u) = 0 uniformly in all directions.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The word "exterior" suggests a domain outside an obstacle, where uniqueness needs a boundary condition: e^{ikr}/r and 0 are two different radiating solutions in |x|>1 with f=0. On the other hand, "in R^3" suggests the whole space. The statement also never says that k is a real positive wavenumber. A precise statement, proposed by a model: Let k>0 and f be compactly supported in R^3. Then (nabla^2 + k^2)u = f on all of R^3 has at most one solution satisfying lim_{r->infinity} r(du/dr - iku) = 0 uniformly in direction (Rellich). In an exterior domain R^3 minus a bounded obstacle, uniqueness holds only when a boundary condition (e.g. Dirichlet or Neumann) is also prescribed on the obstacle. Not yet confirmed by a person of the field.

**B4:** The free-space Fresnel propagator is unitary on L^2(R^2) for every real z, since it is the Fourier multiplier exp(-i z (kx^2+ky^2)/(2k)) of modulus 1; it forms a group.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`eLpNorm_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticOperators.lean#L254), [`mem_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/AdmissibleSmoothVectors/FinOfPI.lean#L36), [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51), [`twist_smul_mem_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/HighestWeights/ModelTwist.lean#L60). Descriptions are in the pack.

**B5:** The Hermite-Gaussian modes with a fixed beam waist parameter at a given plane z form a complete orthonormal basis of L^2(R^2). Their scale and Gouy phase change with z, but the family remains a basis.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`exists_adapted`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/PowerSumTraces/EigSummands.lean#L17), [`integrable_gaussian_plane`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/TubeChainHolds.lean#L171), [`orth_sum_lemma`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KernelSumBoundUniform.lean#L72), [`parseval_integral`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/ConvolutionKernels/TraceKer.lean#L17). Descriptions are in the pack.

### Coherence theory

**C1:** For a wide-sense stationary random process, the power spectral density is the Fourier transform of the autocorrelation function (Wiener-Khinchin theorem).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines the power spectral density and omits the regularity hypotheses the theorem needs. For a general wide-sense stationary process the autocorrelation need not have a Fourier transform as a function: it may not be integrable, and a process that is not mean-square continuous need not have a spectral representation at all. In general Khinchin's theorem gives only a spectral distribution (a measure), not a density. A precise statement, proposed by a model: Let X(t) be a wide-sense stationary process that is mean-square continuous, with autocorrelation R(τ)=E[X(t+τ)X*(t)]. Then R(τ)=∫e^{iωτ}dF(ω) for a unique bounded nondecreasing spectral distribution F (Wiener–Khinchin). If R is absolutely integrable, F has a density S(ω)=(1/2π)∫R(τ)e^{-iωτ}dτ, which equals lim_{T→∞}(1/2T)E|∫_{-T}^{T}X(t)e^{-iωt}dt|^2, the power spectral density. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (5): [`UpperTheory.Reformulated.B.Yzb9.fourierInv_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueSelfDualHaarMeasureInfiniteAdeles.lean#L71), [`fourierInv_eq_integral`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/DixmierMalliavinLine.lean#L434), [`integral_fourierInv_smul_eq_of_integrable`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/PartialDifferential/EllipticParametrix.lean#L88), [`inversion_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ExistsUnipotentInvariantCompactlySupportedWeight.lean#L306) and 1 more. Descriptions are in the pack.

**C2:** For a spatially incoherent source, the van Cittert-Zernike theorem gives the mutual intensity in the far field or paraxial region as proportional to the Fourier transform of the source intensity, multiplied by a quadratic phase factor depending on the two points.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out the quasi-monochromatic assumption that the theorem needs; mutual intensity and the wavelength scaling are only meaningful under it. It also does not say what the Fourier transform is evaluated at (the separation of the two points scaled by λz) or what the quadratic phase factor is, so the claimed form cannot be checked. A precise statement, proposed by a model: For a quasi-monochromatic, spatially incoherent planar source with intensity I(ξ), observed at distance z under the paraxial (Fresnel) approximation, the mutual intensity at points x1 and x2 is J(x1,x2) = (e^{-iψ}/(λz)^2) ∫ I(ξ) exp[-i(2π/λz) ξ·(x1−x2)] dξ, with ψ = (π/λz)(|x2|^2 − |x1|^2) (sign conventions vary). Thus J is proportional to the Fourier transform of the source intensity evaluated at (x1−x2)/(λz), multiplied by a phase factor that depends on |x1|^2 − |x2|^2. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (5): [`UpperTheory.Reformulated.B.Yzb9.fourierInv_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueSelfDualHaarMeasureInfiniteAdeles.lean#L71), [`fourier_cexp_neg_pi_mul_norm_sq_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/SummableLatticeExpNegPiMulNormSqDiv.lean#L202), [`fourier_shift`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/UnitaryRepFormalDegreeBound.lean#L392), [`gl_fourier_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/FlagUnipotentLattices/MinkowskiFactorialBounds/IntegrableOnIoiTruncatedPowerMoment.lean#L34) and 1 more. Descriptions are in the pack.

**C3:** The mutual coherence function Gamma(r1, r2, tau) of a stationary optical field is non-negative definite, and consequently the magnitude of the complex degree of coherence |gamma(r1, r2, tau)| is bounded above by 1.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`UpperTheory.Reformulated.B.DYhd3.main`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/TendstoZeroOfSumSqLe.lean#L18), [`cauchy_schwarz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/UnitaryRepFormalDegreeBound.lean#L69), [`csq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/PartitionUnitySmooth/ReNonnegPsd.lean#L74), [`hermitianForm_norm_sq_le_re_mul_re`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/PointAveraging/MinkowskiBalls/ValLeOneOfLc.lean#L31) and 2 more. Descriptions are in the pack.

**C4:** A continuous, non-negative definite cross-spectral density W on a bounded domain admits a coherent-mode (Mercer) expansion W=sum lambda_n phi_n*(r1) phi_n(r2), with lambda_n>=0. Hilbert-Schmidt alone gives an L^2 convergent expansion.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Mercer's theorem needs a compact (closed and bounded) domain, or W square-integrable, and its conclusion is absolute and uniform convergence, which the statement never says. The second sentence is a separate fact and is wrong as phrased: Hilbert–Schmidt alone gives no eigen-expansion with lambda_n >= 0. You also need W Hermitian, which gives real eigenvalues, and non-negative definite, which gives lambda_n >= 0. A precise statement, proposed by a model: Let W(r1,r2) be continuous, Hermitian and non-negative definite on D×D, with D closed and bounded. Then W(r1,r2) = sum_n lambda_n phi_n*(r1) phi_n(r2), where lambda_n >= 0 and phi_n are orthonormal eigenfunctions of the integral operator with kernel W, and the series converges absolutely and uniformly on D×D (Mercer). Separately, if W is only Hermitian and Hilbert–Schmidt, the same eigen-expansion holds with real lambda_n and convergence in L^2(D×D). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`exists_hilbertBasis_eigenvectors`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/CompactSelfAdjoint.lean#L138), [`exists_hilbertBasis_eigenvectors_hasSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/CompactSelfAdjoint.lean#L157), [`tsum_setIntegral_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsCompOfIsTraceClass.lean#L355). Descriptions are in the pack.

**C5:** For a paraxial wave field propagating in free space, the Wigner distribution function W(x, p, z) is invariant along straight-line geometric rays, satisfying W(x, p, z) = W(x - z p / k, p, 0).

Answer: no match found.

### Geometric optics

**D1:** For an asymptotic solution u(r) ~ A(r) exp(i k S(r)) to the Helmholtz equation (nabla^2 + k^2 n(r)^2) u = 0 in the high-frequency limit k -> infinity, the phase function S satisfies the eikonal equation |grad S|^2 = n^2.

Answer: no match found.

**D2:** In the high-frequency asymptotic expansion of the Helmholtz equation, the leading-order amplitude A satisfies the transport equation div(A^2 grad S) = 0, which expresses conservation of energy flux along ray tubes.

Answer: no match found.

**D3:** A curve r(s) is a stationary point of the optical path length integral of n ds if and only if it satisfies the ray equation d/ds(n dr/ds)=grad n (Fermat's principle).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`hasDerivAt_intervalIntegral`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/LocalPseudoCoefficientExistenceUnitaryGroup.lean#L147), [`hasDerivAt_local`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/HarishChandraModules/BesselParameterIntegrals/SmoothCyclicVectors/SmoothVec.lean#L69). Descriptions are in the pack.

**D4:** For a smooth amplitude g of compact support in R^n and a phase f with only non-degenerate critical points, the stationary phase integral is asymptotic to a sum over critical points of order k^{-n/2}; in 2D this is O(1/k).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The integral is never written down, so the setting is not fixed. Also, f is not stated to be real-valued and smooth, and the leading term is not given, so "asymptotic to a sum of order k^{-n/2}" is too vague to check (the order is really an upper bound, since terms vanish where g(x0)=0). A precise statement, proposed by a model: Let I(k)=∫_{R^n} g(x) e^{ik f(x)} dx, where g ∈ C_c^∞(R^n) and f ∈ C^∞(R^n) is real-valued with only non-degenerate critical points in supp g (hence finitely many, x_1,…,x_m). Then as k→∞, I(k) = Σ_j (2π/k)^{n/2} |det f''(x_j)|^{-1/2} e^{iπ sgn f''(x_j)/4} e^{ik f(x_j)} g(x_j) + O(k^{-n/2-1}). In particular I(k)=O(k^{-n/2}), which is O(1/k) for n=2, and I(k)=O(k^{-∞}) if there are no critical points in supp g. Not yet confirmed by a person of the field.

**D5:** For a paraxial ray-transfer matrix acting on (y, n·angle), det M = 1. If the angle rather than n·angle is used, det M = n1/n2.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The relation det M = n1/n2 is right in substance, but the statement never defines n1 and n2. Since swapping them inverts the result, it must say that n1 is the index of the input medium and n2 that of the output medium (and that n is the local refractive index at each reference plane). A precise statement, proposed by a model: For a paraxial ray-transfer matrix M relating (y2, n2·θ2) to (y1, n1·θ1), where n1 and n2 are the refractive indices at the input and output planes, det M = 1. If the ray vector is (y, θ) instead, det M = n1/n2, which equals 1 when the input and output media are the same. Not yet confirmed by a person of the field.

### Polarization and electromagnetism

**E1:** For a monochromatic plane electromagnetic wave in a homogeneous, isotropic, source-free medium, the electric field E, magnetic field H, and wavevector k are mutually orthogonal.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Transversality requires ε, μ ≠ 0 and, for geometric orthogonality, a real wavevector (a uniform plane wave in a lossless medium). If ε(ω)=0, as for a plasma at ω=ω_p, a longitudinal mode with E ∥ k and H=0 exists. If k is complex (lossy medium or evanescent wave), E·k = H·k = 0 holds only in the complex bilinear sense, and the physical fields need not be perpendicular to the propagation or attenuation directions. A precise statement, proposed by a model: For a monochromatic plane wave E₀e^{i(k·x−ωt)} in a homogeneous, isotropic, source-free, linear medium with nonzero ε and μ, Maxwell's equations give k·E₀ = 0 and H₀ = (k×E₀)/(ωμ), so k·H₀ = 0 and E₀·H₀ = 0. When k is real (a uniform plane wave in a lossless medium), E, H and k are mutually orthogonal real vectors. Not yet confirmed by a person of the field.

**E2:** Poynting's theorem: the divergence of S=E x H equals -dw/dt - J·E. Integrated over V, the outward flux of E x H plus the rate of change of stored energy plus the work done on charges equals zero.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The energy density w is never defined. Identifying it as stored field energy, w = ½(E·D + B·H), requires linear media with negligible dispersion and loss, which Jackson assumes. In general media, E·∂D/∂t + H·∂B/∂t need not be the time derivative of any energy density. A precise statement, proposed by a model: For fields in a linear, non-dispersive, lossless medium, with S = E×H and w = ½(E·D + B·H), the local form is ∇·S + ∂w/∂t = −J·E. Integrating over a fixed volume V with boundary ∂V gives ∮_{∂V} S·n da + d/dt ∫_V w dV + ∫_V J·E dV = 0, the outward energy flux plus the rate of change of field energy plus the work done on charges. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`hasFDerivAt_integral_smul_param`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/SchwartzVanishingDecomposition.lean#L29), [`integral_partial_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ArchimedeanSchwartz/ArchimedeanDerivatives/IntegralHWMul.lean#L143), [`parts`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/BesselOrbitBounds/BesselMapUniqueness/BesselMapUniqGapAlt.lean#L1086). Descriptions are in the pack.

**E3:** A linear, non-depolarizing, lossless optical element acting on transverse monochromatic plane waves is represented by a 2x2 unitary Jones matrix.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (7): [`dm_UhU`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/CasimirCoefficients/DecMomentsA.lean#L54), [`f1alg_unit_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/RealPlaceAnalysis/RealPlaceTaylor/MemUnitaryGroupIffMulConjTranspose.lean#L118), [`inner_unitary_mulVec_eq_inner`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/BesselUnipotentMulVecMiddleVec.lean#L39), [`mem_unitaryGroup_iff_mul_conjTranspose`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/RealPlaceAnalysis/RealPlaceTaylor/MemUnitaryGroupIffMulConjTranspose.lean#L122) and 3 more. Descriptions are in the pack.

**E4:** For any quasi-monochromatic electromagnetic wave, the four real Stokes parameters satisfy S0^2 >= S1^2 + S2^2 + S3^2, with equality if and only if the wave is completely polarized.

Answer: no match found.

**E5:** If a linear optical susceptibility chi(omega) corresponds to a causal response function, is analytic in the upper half of the complex omega-plane, and decays sufficiently fast as |omega| -> infinity, then its real and imaginary parts are Hilbert transforms of each other.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`cauchy_parallelogram_upper_half_plane`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CuspFormsEqZeroOfPeriodSubConjCoboundary.lean#L619), [`rect_left`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TruncatedPerronPsi.lean#L187), [`top_side_integral_tendsto_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CuspFormsEqZeroOfPeriodSubConjCoboundary.lean#L800). Descriptions are in the pack.

### Angular spectrum transfer function

**R1:** Free-space propagation multiplies the angular spectrum by exp(i z sqrt(k^2-kx^2-ky^2)); the Fresnel approximation expands the square root to second order.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`norm_cexp_mul_I_sub_one_sub_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/NormIteratedFDerivRemCompLe.lean#L52), [`taylor2`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/BlockHeckeSlices/CuspidalNormBounds/CompShift.lean#L265). Descriptions are in the pack.

### Fourier transform of lens

**R2:** A thin lens of focal length f gives the Fourier transform of the input field in its back focal plane, with a quadratic phase factor.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It does not say where the input lies relative to the lens, so the quadratic phase factor is unspecified (it vanishes when the input is in the front focal plane). It also omits the frequency scaling f_X = u/(λf), the paraxial (Fresnel) approximation, and the neglect of the finite lens aperture. A precise statement, proposed by a model: In the paraxial (Fresnel) approximation, with the lens aperture neglected, let a thin lens of focal length f be illuminated by a monochromatic plane wave of wavelength λ, with the input field U_0 placed a distance d in front of the lens. Then the back-focal-plane field is U_f(u,v) = [1/(iλf)] exp[i(k/2f)(1 − d/f)(u²+v²)] ∫∫ U_0(ξ,η) exp[−i2π(ξu+ηv)/(λf)] dξ dη. That is, it is the Fourier transform at f_X = u/(λf), f_Y = v/(λf), times a quadratic phase factor that vanishes when d = f. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`_root_.GlobalTheory.fourier_inversion_haar_symm_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/FourierInversionHaarSymmForm.lean#L80), [`fourier_cexp_neg_pi_mul_norm_sq_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/SummableLatticeExpNegPiMulNormSqDiv.lean#L202). Descriptions are in the pack.

### Rayleigh-sommerfeld diffraction

**R3:** The Rayleigh-Sommerfeld diffraction integral expresses the field in z>0 as a convolution of the aperture field with the kernel derived from the Green's function.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what "the kernel derived from the Green's function" is, and it does not say which Rayleigh-Sommerfeld solution is meant. It also omits the hypotheses: a monochromatic field obeying the Helmholtz equation in z>0, the Sommerfeld outgoing radiation condition, and a known field (or normal derivative) on the whole plane z=0. As written it is too vague to check. A precise statement, proposed by a model: Let U satisfy the Helmholtz equation (∇²+k²)U=0 in z>0 and the Sommerfeld radiation condition, with boundary values U(x',y',0) given on the plane z=0. Then U(x,y,z) = ∫∫ U(x',y',0) h(x−x',y−y',z) dx'dy', with kernel h(x,y,z) = −(1/2π) ∂/∂z (e^{ikr}/r) = (z/(2π r²))(1/r − ik) e^{ikr}, where r = √(x²+y²+z²). This is the first Rayleigh-Sommerfeld formula, obtained from the Dirichlet Green's function for the half-space. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`convolution_pairing_fubini`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/EndomorphismSlices/FiniteAdelicEstimates/ConvMul.lean#L52), [`fderiv_integral_mul_kernel_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CentreEnvelopingAlgebraCommuteRealLieSmoothing.lean#L26). Descriptions are in the pack.

### Uncertainty and gaussian beams

**R4:** The Gaussian beam is a paraxial solution whose complex beam parameter transforms by the ABCD law.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement names the 'complex beam parameter' and the 'ABCD law' without defining either. It also does not say which systems the law applies to, namely paraxial first-order (ray-matrix) optical systems, so it is too vague to check as a theorem. A precise statement, proposed by a model: The fundamental Gaussian beam u ∝ (1/q(z)) exp(-ik r²/(2q(z))) solves the paraxial Helmholtz equation, with complex beam parameter q defined by 1/q = 1/R - iλ/(πw²), where R is the wavefront curvature radius and w the spot size. On passing through any paraxial optical system with ray-transfer matrix [[A,B],[C,D]], the beam stays Gaussian and its parameter transforms as q₂ = (A q₁ + B)/(C q₁ + D). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`coe_modularGroup_smul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/WeierstrassPTorsionIsModularFamily.lean#L27), [`coe_smul_tri`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/NewformLiftLocalType.lean#L501), [`comp_frac`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/MobiusActionUpperHalfPlane.lean#L35), [`smul_SL_coe`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/UnramifiedIntegrals/ModGmForm.lean#L22). Descriptions are in the pack.

### Optical transfer function

**R5:** For incoherent imaging, the OTF is the normalized Fourier transform of the intensity point-spread function, equal to the autocorrelation of the pupil function.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. As written, the OTF is not equal to the raw autocorrelation of the pupil function. It is the autocorrelation normalized by its value at zero frequency (the pupil area), with the pupil coordinates scaled by λz_i (so that it is really the amplitude transfer function that is autocorrelated). The statement also leaves out the assumption of a space-invariant (isoplanatic) system, which the definition of an OTF needs. A precise statement, proposed by a model: For a space-invariant incoherent imaging system with intensity PSF |h|^2, the OTF is H(fx,fy) = F{|h|^2}(fx,fy) / F{|h|^2}(0,0). Equivalently, it is the normalized autocorrelation of the amplitude transfer function: H(fx,fy) = ∬ P(λz_i ξ, λz_i η) P*(λz_i(ξ−fx), λz_i(η−fy)) dξ dη divided by ∬ |P(λz_i ξ, λz_i η)|^2 dξ dη, where P is the pupil function and z_i is the image distance. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`UpperTheory.Reformulated.B.Yzb9.fourierInv_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueSelfDualHaarMeasureInfiniteAdeles.lean#L71), [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51), [`v_normsq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/OrbitalIntegralAeConvergenceContinuity.lean#L1338). Descriptions are in the pack.
