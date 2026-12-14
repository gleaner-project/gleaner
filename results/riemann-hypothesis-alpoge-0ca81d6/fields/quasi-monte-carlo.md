# What the proof holds for quasi-Monte Carlo methods and pseudorandom numbers

**In short:** Of the 29 facts on this list, the proof holds a full statement for 0 and a special case for 2. For 14 it holds only general lemmas, and for 13 no match was found. On its route, the proof relies on 1 published results that the field uses itself and 0 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 2 | 5 |
| only a lemma that a proof of it could use | 14 | 21 |
| no match found | 13 | 3 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Uniform distribution of sequences | 5 | 0 | 0 | 1 | 4 |
| Discrepancy theory | 5 | 0 | 0 | 1 | 4 |
| Exponential sums | 5 | 0 | 1 | 3 | 1 |
| Lattice rules | 5 | 0 | 0 | 4 | 1 |
| Pseudorandom number generators | 4 | 0 | 0 | 3 | 1 |
| Koksma–hlawka inequality | 1 | 0 | 0 | 0 | 1 |
| Digital nets | 1 | 0 | 0 | 0 | 1 |
| Component-by-component construction | 1 | 0 | 0 | 1 | 0 |
| Gauss sum bound | 1 | 0 | 1 | 0 | 0 |
| Inversive generators | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/quasi-monte-carlo.needs.json` and `packs/quasi-monte-carlo.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+quasi-monte-carlo%3A+); the form asks for the same three things.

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

- **A definition:** [dual](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/HermitianLattices/StatementLat.lean#L31) [definition that the proof introduces]. Error analysis of lattice rules uses the dual lattice, for example the Zaremba index and worst-case error formulas summed over dual lattice points. In the proof: a definition of the proof that 5,489 declarations need; its statement needs 1 definitions of the proof.

One of the two models named 3 more; they are in `packs/quasi-monte-carlo.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| C4 | [`normSq_geomSum_le_fejer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ChebyshevPsiProgressionRelativeError.lean#L832) | special case | both models | not found in the base library by the checks | yes |
| R4 | [`exists_gauss`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/QuadraticCharacters/GaussRoot.lean#L16) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | yes |
| R4 | [`gauss_normSq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/EventuallyLocalDensityStandardLatticeBound.lean#L110) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | no |
| R4 | [`sq_sum_addChar_quadraticMap`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/FromBlocksMapIntCastMemSymplecticGroup.lean#L207) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | no |

## Every fact on the list

### Uniform distribution of sequences

**A1:** A sequence x_1, x_2, ... in [0, 1)^s is uniformly distributed modulo 1 if and only if for every nonzero integer vector h in Z^s, the average of exp(2*pi*i * dot(h, x_n)) for n = 1 to N converges to 0 as N goes to infinity.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`cube_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/CoefficientConvolutionHolds.lean#L47), [`integral_Icc_cexp_dotProduct`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/ThetaMetrics/ExistsEventuallyNormRiemannThetaTermLe.lean#L424), [`integral_Icc_tsum_mul_cexp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/ThetaMetrics/ExistsEventuallyNormRiemannThetaTermLe.lean#L442). Descriptions are in the pack.

**A2:** If 1, alpha_1, ..., alpha_s are linearly independent over the rationals, then the sequence (n*alpha_1 mod 1, ..., n*alpha_s mod 1) for n = 1, 2, ... is uniformly distributed in [0, 1)^s.

Answer: no match found.

**A3:** If for every positive integer h, the difference sequence x_{n+h} - x_n is uniformly distributed modulo 1, then the sequence x_n is uniformly distributed modulo 1.

Answer: no match found.

**A4:** If P is a real polynomial with at least one irrational non-constant coefficient, then P(n) mod 1 is uniformly distributed (Weyl). The degree is irrelevant; the irrational coefficient must be a non-constant one.

Answer: no match found.

**A5:** A sequence x_n in [0, 1)^s is uniformly distributed modulo 1 if and only if for every Riemann-integrable function f on [0, 1]^s, the average of f(x_n) for n = 1 to N converges to the integral of f over [0, 1]^s as N goes to infinity.

Answer: no match found.

### Discrepancy theory

**B1:** If f is a function of bounded variation V(f) in the sense of Hardy and Krause on [0, 1]^s, and P is a point set of N points in [0, 1)^s with star discrepancy D_N^*(P), then the absolute integration error |(1/N) sum_{x in P} f(x) - integral_{[0,1]^s} f(u) du| is at most V(f) * D_N^*(P).

Answer: no match found.

**B2:** The Erdős–Turán–Koksma inequality: D_N^* <= C_s (1/H + sum over 0<||h||_inf<=H of (1/r(h)) |(1/N) sum exp(2 pi i h.x)|), with r(h)=prod max(1,|h_j|), which holds for the (extreme) discrepancy and hence for the star discrepancy.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The inequality itself is true. But the statement never defines the point set x_1,…,x_N in [0,1)^s, the summation index n in the exponential sum, the range of H (any positive integer), or what C_s is (a constant depending only on s, e.g. (3/2)^s with 2/(H+1) in place of 1/H). A precise statement, proposed by a model: For any points x_1,…,x_N in [0,1)^s and any positive integer H, the extreme discrepancy satisfies D_N ≤ (3/2)^s ( 2/(H+1) + Σ_{0<‖h‖_∞≤H} (1/r(h)) |(1/N) Σ_{n=1}^N e^{2πi h·x_n}| ), where h ranges over Z^s and r(h)=∏_j max(1,|h_j|). Since D_N^* ≤ D_N, the same bound holds for the star discrepancy D_N^*. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`cube_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/CoefficientConvolutionHolds.lean#L47), [`norm_le_tsum_of_cube_fourierCoeff_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/NormLeTsumOfCubeFourierCoeffLe.lean#L166). Descriptions are in the pack.

**B3:** Roth's theorem: for any N-point set in [0,1)^s with s>=2, the L2 discrepancy is >= c_s (log N)^{(s-1)/2}/N.

Answer: no match found.

**B4:** There exists a positive constant c such that for any N-point set P in [0, 1)^2, the star discrepancy satisfies D_N^*(P) >= c * (log N) / N.

Answer: no match found.

**B5:** If b_1, ..., b_s are pairwise coprime integers >= 2, then the first N points of the Halton sequence in bases b_1, ..., b_s have star discrepancy D_N^* <= C(b_1, ..., b_s) * (log N)^s / N + O((log N)^{s-1} / N).

Answer: no match found.

### Exponential sums

**C1:** Weyl's inequality: |sum_{n=1}^N e(P(n))| << N^{1+epsilon} (1/q + 1/N + q/N^k)^{1/2^{k-1}}, where alpha is the leading coefficient and |alpha-a/q|<=1/q^2.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement omits the coprimality condition (a,q)=1, and the inequality is false without it. It also never says that P is a real polynomial of degree k≥2 (so k is undefined), that a and q are integers with q≥1, or that the implied constant depends on k and ε. A precise statement, proposed by a model: Let k≥2 and let P(x)=αx^k+…, a polynomial with real coefficients of degree k. Suppose a∈ℤ and q∈ℕ satisfy (a,q)=1 and |α−a/q|≤q^{-2}. Then for every ε>0, |Σ_{n=1}^N e(P(n))| ≪_{k,ε} N^{1+ε}(1/q+1/N+q/N^k)^{2^{1-k}}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`weyl_differencing`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanSiegelWeilIntegralIdentity.lean#L509). Descriptions are in the pack.

**C2:** Let chi be a nontrivial multiplicative character of order d > 1 of the finite field F_q, and let f in F_q[x] be a polynomial of degree m >= 1 that is not of the form c * g(x)^d. Then |sum_{x in F_q} chi(f(x))| <= (m - 1) * sqrt(q).

Answer: no match found.

**C3:** Weil bound: for nontrivial additive character psi of F_q and f of degree m with gcd(m,q)=1, |sum psi(f(x))| <= (m-1) sqrt(q).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`charSum_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedVolumeStatements/GenericRatioOfBoundHolds.lean#L445). Descriptions are in the pack.

**C4:** van der Corput inequality: for 1<=H<=N, |sum z_n|^2 <= ((N+H)/H) sum |z_n|^2 + (2(N+H)/H^2) sum_{h=1}^{H-1} (H-h) Re sum_{n=1}^{N-h} z_{n+h} conj(z_n).

Answer: a special case.

- [`normSq_geomSum_le_fejer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ChebyshevPsiProgressionRelativeError.lean#L832) (a special case; judged by both models; not found in the base library by the checks): For a complex number w with modulus at most 1 and a natural number J, the squared modulus of the sum of w^j over j from 0 to J is at most (J+1) plus twice the sum over j from 1 to J of (J+1−j) times the real part of w^j.
- Lemmas that a proof could use (4): [`normSq_sum_conj_mul_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsHormanderPeakCutoffSingularWeights.lean#L822), [`norm_pair_sq_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/InterpStatementPfG.lean#L91), [`norm_sum_mul_sq_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/SiegelLatticeTheory/CasimirReductionTheory/OneParameterDerivatives/TauReduction/BlockGramReduction/FreeQuotientRank.lean#L43), [`re_dot_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/GaussianKernelIntegrableOnThinSlab.lean#L480). Descriptions are in the pack.

**C5:** Pólya–Vinogradov: |sum_{n=M+1}^{M+N} chi(n)| << sqrt(q) log q for non-principal chi mod q, with an absolute implied constant (e.g. <= sqrt(q) log q holds only for primitive chi up to a constant).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The main bound is the correct Pólya–Vinogradov inequality. It holds for every non-principal χ mod q, primitive or not, with an absolute implied constant. The parenthetical is garbled: it suggests the bound is restricted to primitive characters, which contradicts the main claim and makes the statement unclear as written. A precise statement, proposed by a model: For every integer q ≥ 2, every non-principal Dirichlet character χ mod q, every integer M and every N ≥ 1, |∑_{n=M+1}^{M+N} χ(n)| ≤ C √q log q, where C is an absolute constant. This covers imprimitive characters as well, since they reduce to the primitive case with divisor-sum losses that are absorbed into the constant. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`char_sum_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsLeNormLFunctionOne.lean#L42), [`norm_character_sum_range_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LandauZeroFreeBounds/ExceptionalZeroBounds/LGrowth.lean#L32), [`norm_partialSum_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/LogDerivDirichletLFunctionLocalZeroSum.lean#L114). Descriptions are in the pack.

### Lattice rules

**D1:** Let L be an integration lattice in R^s with dual lattice L^perp, and let f be a 1-periodic function on R^s with absolutely convergent Fourier series f(x) = sum_{h in Z^s} f_hat(h) * exp(2*pi*i * dot(h, x)). Then the quasi-Monte Carlo average of f over L intersect [0, 1)^s minus the integral of f over [0, 1]^s equals sum_{h in L^perp without {0}} f_hat(h).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`integral_Icc_tsum_mul_cexp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/ThetaMetrics/ExistsEventuallyNormRiemannThetaTermLe.lean#L442), [`integral_tsum_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/NewformLiftWhittakerExpansion.lean#L229), [`norm_le_tsum_of_cube_fourierCoeff_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/NormLeTsumOfCubeFourierCoeffLe.lean#L166). Descriptions are in the pack.

**D2:** For prime N and alpha>1, there is z with P_alpha(z,N) <= C(s,alpha) (log N)^{s alpha}/N^alpha (Korobov), obtained by averaging; the bound holds for s>=2.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_le_wtSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/KernelHalfChainNumbersAnyLevelPrime.lean#L460). Descriptions are in the pack.

**D3:** The squared worst-case error of a rank-1 lattice rule in H_{s,alpha,gamma} equals sum over h != 0 with h.z = 0 mod N of the product over j of r_{alpha,gamma_j}(h_j), where r(h_j)=1 if h_j=0 and gamma_j/|h_j|^alpha otherwise; the weights factor holds for the standard normalization.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The formula is the standard one, but the statement never says what H_{s,alpha,gamma} is (the weighted Korobov space, with which norm and which convention for alpha). It also omits the condition alpha > 1, under which the space is a reproducing kernel Hilbert space and the series converges. The closing clause 'the weights factor holds for the standard normalization' is too vague to check. A precise statement, proposed by a model: Let alpha > 1 and gamma_j > 0, and let H_{s,alpha,gamma} be the weighted Korobov space of 1-periodic functions on [0,1]^s with norm ||f||^2 = sum_{h in Z^s} |hat f(h)|^2 r_{alpha,gamma}(h), where r_{alpha,gamma}(h) = prod_{j: h_j != 0} |h_j|^alpha / gamma_j. Then the rank-1 lattice rule with N points x_k = {k z / N} and generating vector z in Z^s has squared worst-case error e^2 = sum_{h != 0, h.z = 0 mod N} prod_{j: h_j != 0} gamma_j / |h_j|^alpha. Not yet confirmed by a person of the field.

**D4:** Strong polynomial tractability of integration in the weighted Korobov space holds if and only if sum_j gamma_j < infinity.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say which error setting it means, nor what weights or smoothness it assumes. The 'iff' holds in the deterministic worst-case setting for product weights. In the randomized setting, plain Monte Carlo already gives strong polynomial tractability for any bounded weights, whether or not sum_j gamma_j converges. A precise statement, proposed by a model: Let H_d be the weighted Korobov space of periodic functions on [0,1]^d with smoothness alpha > 1/2 (alpha > 1 in the convention where the Fourier weights are |h_j|^alpha) and product weights 1 >= gamma_1 >= gamma_2 >= ... > 0. Then multivariate integration in the deterministic worst-case setting (absolute or normalized error, which coincide since the initial error is 1) is strongly polynomially tractable if and only if sum_{j=1}^infty gamma_j < infinity. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`key`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaSubValueZeroRapidDecay.lean#L137), [`sum_sub_le_tsum'`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/PairingTriangular.lean#L87). Descriptions are in the pack.

**D5:** The squared worst-case error is integral_{[0,1]^{2s}} K(x,y) dx dy - (2/N) sum_{x in P} integral K(x,y) dy + (1/N^2) sum_{x,y in P} K(x,y), with an integrable kernel.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says which worst-case error it means. It omits the QMC rule over an N-point set P in [0,1]^s and the unit ball of the reproducing kernel Hilbert space H(K), and it does not require K to be a reproducing (symmetric positive semidefinite) kernel. 'An integrable kernel' alone does not define a worst-case error, so the formula cannot be checked as written. A precise statement, proposed by a model: Let K be a reproducing kernel on [0,1]^s with reproducing kernel Hilbert space H(K), and assume ∫_{[0,1]^s} sqrt(K(x,x)) dx < ∞ (so that integration is a bounded functional on H(K)). For an N-point set P ⊂ [0,1]^s, the worst-case error of the QMC rule (1/N)∑_{x∈P} f(x) over the unit ball of H(K) satisfies e^2(H(K),P) = ∫_{[0,1]^{2s}} K(x,y) dx dy − (2/N)∑_{x∈P} ∫_{[0,1]^s} K(x,y) dy + (1/N^2)∑_{x,y∈P} K(x,y). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`actLin2`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/HeckeFubiniCompatibility/SmoothOfHolds.lean#L603), [`oneS`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/InductionEstimates/BorelHeckeBounds/HeckeShiftSums/ContinuousLeviUnipotentPath.lean#L1020), [`weak_integral_ae_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/RightConvolutionOperatorAeEqIntegralAdelic.lean#L68). Descriptions are in the pack.

### Pseudorandom number generators

**E1:** A linear congruential generator x_{n+1} = (a*x_n + c) mod m with m >= 2 and c != 0 has full period m if and only if gcd(c, m) = 1, every prime factor of m divides a - 1, and if 4 divides m then 4 divides a - 1.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`image_mod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/RtRt.lean#L182). Descriptions are in the pack.

**E2:** A linear feedback shift register of length k over F_2 with nonzero initial state has the maximum possible period 2^k - 1 if and only if its characteristic polynomial is a primitive polynomial of degree k over F_2.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`regular_iff_degree`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CuspidalLabelUnique.lean#L124). Descriptions are in the pack.

**E3:** In a maximum-period linear feedback shift register of length k over F_2, every nonzero k-bit tuple appears exactly once in a full period of length 2^k - 1, and every t-bit tuple with 1 <= t <= k appears 2^{k-t} times, except the all-zero tuple which appears 2^{k-t} - 1 times.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`card_nonzero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedVolumeStatements/GenericRatioOfBoundHolds.lean#L350), [`pow_card_pow_sub_one_of_root`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ShintaniLiftKillsProductOfCuspForms.lean#L471), [`root_pow_sub_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PadicSubsetSums/StableGradedCounts/CoeffZeroNeZeroOfIrreducible.lean#L169). Descriptions are in the pack.

**E5:** For a linear congruential generator modulo m with multiplier a, the maximum distance between adjacent parallel hyperplanes covering all s-tuples of consecutive normalized outputs (1/m)*(x_n, ..., x_{n+s-1}) equals 1 / ||v||_2, where v is a shortest nonzero vector in the dual lattice of the lattice generated by (1, a, ..., a^{s-1}) and m * e_j.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement mixes two scalings. The lattice generated by (1,a,...,a^{s-1}) and m·e_j is the unnormalized point lattice, but the distance is asked for the normalized points (1/m)(x_n,...). The dual of the unnormalized lattice is (1/m)L*, so 1/||v||_2 = m/ν_s. That is the spacing for raw integer outputs, and it is m times too large for the normalized points. A precise statement, proposed by a model: For an LCG x_{n+1} = (a x_n + c) mod m with full period, the s-tuples (1/m)(x_n,...,x_{n+s-1}) lie on a translate of the lattice generated by (1/m)(1,a,...,a^{s-1}) and e_1,...,e_s. The maximum distance between adjacent parallel hyperplanes covering them is 1/ν_s, where ν_s = min{||u||_2 : u ∈ Z^s \\ {0}, u_1 + a u_2 + ... + a^{s-1} u_s ≡ 0 (mod m)} is the length of a shortest nonzero vector of the dual of that normalized lattice. Equivalently, the spacing is m/ν_s for the unnormalized integer tuples. Not yet confirmed by a person of the field.

### Koksma–hlawka inequality

**R1:** Sharp error bound |QMC error| <= V_HK(f) D_N^*(P), together with the existence of sequences with D_N^* = O((log N)^s/N).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement joins two separate theorems: the Koksma–Hlawka inequality and the existence of low-discrepancy sequences. It also leaves undefined the dimension s, the class of f (bounded Hardy–Krause variation on [0,1]^s), and what 'QMC error' and D_N^* mean. Both facts are true once these are stated. A precise statement, proposed by a model: Koksma–Hlawka inequality: if f has bounded variation V_HK(f) on [0,1]^s in the sense of Hardy and Krause, then for any points x_1,…,x_N in [0,1)^s, |(1/N)Σ_{n=1}^N f(x_n) − ∫_{[0,1]^s} f(u)du| ≤ V_HK(f)·D_N^*(x_1,…,x_N), where D_N^* is the star discrepancy; the bound is sharp in the sense that for every point set and every ε>0 some f with V_HK(f)=1 has error exceeding D_N^*−ε. (Separate fact) For each dimension s there exist infinite sequences in [0,1)^s, for example Halton sequences or (t,s)-sequences, whose first N terms satisfy D_N^* = O((log N)^s/N). Not yet confirmed by a person of the field.

### Digital nets

**R2:** A (t,m,s)-net in base b has star discrepancy O(b^t (log N)^{s-1}/N), and Sobol/Niederreiter sequences are (t,s)-sequences.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement bundles two separate facts: a discrepancy bound for nets, and the claim that Sobol and Niederreiter sequences are (t,s)-sequences. It also never says that N = b^m or that the implied constant depends only on b and s. A precise statement, proposed by a model: Let P be a (t,m,s)-net in base b consisting of N = b^m points in [0,1)^s. Then D*_N(P) ≤ c(b,s) b^t (log N)^{s-1}/N + O(b^t (log N)^{s-2}/N), where c(b,s) depends only on b and s. (Separately: Sobol sequences are (t,s)-sequences in base 2, and Niederreiter sequences are (t,s)-sequences in prime-power base b.) Not yet confirmed by a person of the field.

### Component-by-component construction

**R3:** CBC construction finds a rank-1 lattice with worst-case error O(N^{-1/2 - delta}) in weighted Korobov space.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbol delta is never defined, and the statement leaves out the smoothness parameter alpha of the Korobov space, the requirement that N be prime, and how the implied constant depends on the dimension and the weights. The known result is the rate N^{-alpha/2+delta} for every delta>0; the stated N^{-1/2-delta} holds only for some unspecified small delta. A precise statement, proposed by a model: Let N be prime and consider the weighted Korobov space of dimension s with smoothness alpha>1 and weights gamma_j. The component-by-component algorithm constructs a generating vector z such that the rank-1 lattice rule has worst-case error e_{N,s}(z) <= C_{s,lambda} (N-1)^{-1/(2lambda)} for every lambda in (1/alpha, 1], which gives order O(N^{-alpha/2+delta}) for any delta>0. The constant C_{s,lambda} is bounded independently of s when sum_j gamma_j^lambda < infinity. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`grid_sum_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/BesselWaveGrids/FourLeOfFive.lean#L112). Descriptions are in the pack.

### Gauss sum bound

**R4:** Quadratic Gauss sums have absolute value sqrt(q), and Kloosterman sums satisfy the Weil bound 2 sqrt(q).

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement leaves out the nondegeneracy hypotheses: the additive character must be nontrivial, q must be odd so that the quadratic character exists, and the Kloosterman parameters a, b must be nonzero. Without them both claims fail. It also bundles two separate theorems into one statement. A precise statement, proposed by a model: Let F_q be a finite field with q odd, η its quadratic character and χ a nontrivial additive character; then the Gauss sum G(η, χ) = Σ_{c∈F_q^*} η(c)χ(c) has |G(η, χ)| = √q. Separately, for any q, any nontrivial additive character χ and any a, b ∈ F_q^*, the Kloosterman sum K(χ; a, b) = Σ_{c∈F_q^*} χ(ac + bc^{-1}) satisfies |K(χ; a, b)| ≤ 2√q (Weil bound). Not yet confirmed by a person of the field.

- [`exists_gauss`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/QuadraticCharacters/GaussRoot.lean#L16) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let K be a field of characteristic zero, and let d be a prime with d ≡ 3 (mod 4). Let ζ be a primitive d-th root of unity in K. Then there is an element G of K with G² = −d such that, for every ring homomorphism σ from K to K and every integer a coprime to d with σ(ζ) = ζ^a, σ(G) equals the Legendre symbol of a modulo d times G.
- [`gauss_normSq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/EventuallyLocalDensityStandardLatticeBound.lean#L110) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let k be a finite field of characteristic not 2, let ψ be a primitive additive character of k with values in the complex numbers, and let S be a symmetric invertible matrix over k indexed by a finite set ι, with t a nonzero element of k. Then the squared absolute value of the sum, over all vectors x in k^ι, of ψ(t·xᵀSx) equals |k| raised to the power |ι|.
- [`sq_sum_addChar_quadraticMap`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/FromBlocksMapIntCastMemSymplecticGroup.lean#L207) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let A and M be finite abelian groups, with A of odd order, let q be an integer-valued quadratic form on A taking values in M, and let ψ be a complex-valued additive character of M such that the only element x of A whose polar form pairs trivially with every y under ψ is zero. Then the square of the character sum of ψ(q(x)) over all x in A equals χ₄(|A|) times |A|, where χ₄ is the nontrivial quadratic character modulo 4 and |A| is the order of A.
- Lemmas that a proof could use (5): [`eisChi_gs`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/IdeleGenerators/HolomorphicIrreducibility/EisChi.lean#L79), [`gauss_inv_ne`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TPropEGW.lean#L208), [`gauss_mul_gauss_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/IdeleGenerators/HolomorphicIrreducibility/ConstSmall.lean#L148), [`gauss_mul_gauss_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TPropEGW.lean#L193) and 1 more. Descriptions are in the pack.

### Inversive generators

**R5:** Inversive congruential generators have discrepancy of s-tuples O(m^{-1/2} (log m)^s), proved through Kloosterman-type exponential sum bounds.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines the generator or the modulus m, and it leaves out the hypotheses of Niederreiter's theorem. The theorem needs a prime modulus p, parameters giving maximal period p, a dimension 2 ≤ s < p, and the discrepancy taken over the full period. The O-constant also depends on s, and this is not stated. A precise statement, proposed by a model: Let p be a prime and let (y_n) be the inversive congruential sequence y_{n+1} ≡ a·ȳ_n + b (mod p), where ȳ is the inverse of y mod p and 0̄ = 0, with a and b chosen so the period is p. Put x_n = y_n/p. Then for 2 ≤ s < p, the discrepancy of the p overlapping points (x_n, …, x_{n+s-1}), 0 ≤ n < p, satisfies D_p^{(s)} = O(p^{-1/2}(log p)^s), with an implied constant depending only on s. The proof uses Weil–Kloosterman-type bounds for exponential sums of rational functions together with the Erdős–Turán–Koksma inequality. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`norm_sum_sq_le_pred_mul_of_avoids_class`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/PrimeMeanValueCharactersTwistIntegralLe.lean#L92). Descriptions are in the pack.
