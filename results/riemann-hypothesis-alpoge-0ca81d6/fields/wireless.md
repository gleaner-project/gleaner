# What the proof holds for wireless communication

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 1. For 16 it holds only general lemmas, and for 13 no match was found. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 1 | 5 |
| only a lemma that a proof of it could use | 16 | 24 |
| no match found | 13 | 1 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Mimo channel capacity | 7 | 0 | 0 | 2 | 5 |
| Fading channel capacity | 6 | 0 | 0 | 3 | 3 |
| Division algebra codes | 6 | 0 | 0 | 4 | 2 |
| Lattice codes | 6 | 0 | 1 | 3 | 2 |
| Gaussian mimo broadcast | 1 | 0 | 0 | 1 | 0 |
| Mmse-gdfe lattice decoding | 1 | 0 | 0 | 0 | 1 |
| Sphere decoding | 1 | 0 | 0 | 1 | 0 |
| Rank criterion | 1 | 0 | 0 | 1 | 0 |
| Wiener-khinchin capacity | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/wireless.needs.json` and `packs/wireless.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+wireless%3A+); the form asks for the same three things.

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

One of the two models named 9 more; they are in `packs/wireless.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| D3 | [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |
| D3 | [`gtA_mink_pi_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L26) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | no |
| D3 | [`hmk_box`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/AdelicClassFiniteness/HmkFactor.lean#L36) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | no |
| D3 | [`measure_le_two_pow_mul_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L22) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | yes |
| D3 | [`minkowski_linear_forms`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsShortOfTraceDet.lean#L72) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified) | yes |

## Every fact on the list

### Mimo channel capacity

**A1:** Capacity is log det(I + (P/n_T) H H^*) averaged over H: E[log det(I + (P/n_T) H H^*)], achieved by x ~ CN(0,(P/n_T)I) (Telatar). Without CSIT this input is optimal.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement leaves out the hypotheses Telatar's result rests on: H has i.i.d. CN(0,1) (Rayleigh) entries, the receiver knows H, and fading is ergodic. Without them, the isotropic input CN(0,(P/n_T)I) is generally not optimal when the transmitter lacks CSI, and the expression is not the capacity. A precise statement, proposed by a model: For the ergodic channel y = Hx + n with n ~ CN(0,I), H having i.i.d. CN(0,1) entries and known perfectly at the receiver but not at the transmitter, and power constraint E[x^*x] ≤ P: the capacity is E[log det(I_{n_R} + (P/n_T) H H^*)], achieved by x ~ CN(0,(P/n_T) I_{n_T}). Not yet confirmed by a person of the field.

**A2:** For H of full rank (or generic i.i.d. Rayleigh), lim C(SNR)/log SNR = min(n_T,n_R), the number of degrees of freedom.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The deterministic full-rank case is right. For i.i.d. Rayleigh fading, the statement omits the model: C must be the ergodic capacity of the fast-fading channel y = Hx + w with H known at the receiver. Without receiver CSI the high-SNR behaviour is different; for i.i.d. fast fading, capacity grows only like log log SNR. C, SNR and the dimensions of H are also left undefined. A precise statement, proposed by a model: Consider y = Hx + w with H an n_R x n_T matrix, w ~ CN(0, I), total power constraint P and SNR = P/N_0. If H is deterministic and full rank, the capacity C(SNR) = max over Tr Q <= SNR of log det(I + H Q H^*) satisfies C(SNR)/log SNR -> min(n_T, n_R). If H has i.i.d. CN(0,1) entries in fast fading and H is known at the receiver, the ergodic capacity C(SNR) = E[log det(I + (SNR/n_T) H H^*)] satisfies the same limit, so the channel has min(n_T, n_R) degrees of freedom. Not yet confirmed by a person of the field.

**A3:** The capacity is max over Q >= 0 with tr Q <= P of log det(I + H Q H^*), achieved by water-filling over the right singular vectors, with powers (mu - 1/sigma_i^2)^+.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines the channel it refers to: y = Hx + n with unit-variance circularly symmetric complex Gaussian noise and H fixed and known at both ends. It also leaves sigma_i (the singular values of H) and the constant mu undefined. The formula as given holds only for unit noise covariance; with noise variance N0, 1/sigma_i^2 becomes N0/sigma_i^2. A precise statement, proposed by a model: For the deterministic channel y = Hx + n, where H is an r x t complex matrix known to transmitter and receiver, n ~ CN(0, I_r), and the input satisfies E[x^*x] <= P, the capacity is C = max_{Q >= 0, tr Q <= P} log det(I_r + H Q H^*). The maximizer is Q = V diag(p_i) V^*, where H = U Sigma V^* is an SVD with nonzero singular values sigma_i, p_i = (mu - 1/sigma_i^2)^+, and mu is chosen so that sum_i p_i = P; this gives C = sum_i log(1 + sigma_i^2 p_i). Not yet confirmed by a person of the field.

**A4:** For an i.i.d. Rayleigh block-fading n_R by n_T MIMO channel with block length T >= n_T + n_R - 1, the optimal diversity gain d*(r) at multiplexing gain r in [0, min(n_T, n_R)] is the piecewise linear function connecting the points (k, (n_T - k)(n_R - k)) for integers k = 0, 1, ..., min(n_T, n_R).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say that the receiver knows the channel realization (coherent detection). Zheng–Tse prove the piecewise-linear tradeoff under that assumption, and without it the noncoherent tradeoff is different (e.g., n_T = n_R = 1, T = 1 gives no positive multiplexing gain). The statement also leaves implicit that d*(r) is the SNR exponent of the error probability of the best scheme family with rate r log SNR, coded over a single block. A precise statement, proposed by a model: For an n_R × n_T MIMO channel Y = sqrt(SNR/n_T) H X + W, with H having i.i.d. CN(0,1) entries, H constant over a block of length T and known at the receiver but not at the transmitter, and additive white Gaussian noise: if T ≥ n_T + n_R − 1, the optimal diversity gain d*(r) is the piecewise-linear curve connecting (k, (n_T − k)(n_R − k)) for k = 0, …, min(n_T, n_R). Here d*(r) is the largest SNR exponent of the error probability achievable by schemes with rate r log SNR. Not yet confirmed by a person of the field.

**A5:** For H with i.i.d. entries of variance 1/n_T, the ESD of H H^* converges a.s. to Marchenko-Pastur with ratio n_R/n_T, assuming finite variance.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never fixes the dimensions of H (n_R × n_T) or the asymptotic regime. The Marchenko–Pastur limit needs n_R, n_T → ∞ with n_R/n_T → β ∈ (0, ∞); a limit law 'with ratio n_R/n_T' is meaningless while that ratio still varies with n. The entries are also normally assumed to have zero mean (centered). A precise statement, proposed by a model: Let H be an n_R × n_T matrix with i.i.d. complex entries of mean zero and variance 1/n_T. As n_R, n_T → ∞ with n_R/n_T → β ∈ (0, ∞), the empirical spectral distribution of H H^* converges almost surely to the Marchenko–Pastur law with ratio parameter β. This law has an atom of mass 1 − 1/β at zero when β > 1 and density on [(1 − √β)^2, (1 + √β)^2]. Not yet confirmed by a person of the field.

**A6:** The PEP is bounded by (prod_{i=1}^r lambda_i)^{-n_R} (SNR/(4 n_T))^{-r n_R}, with lambda_i the nonzero eigenvalues of (X1-X2)(X1-X2)^*, for Rayleigh fading.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bound is right in form, but the statement never fixes the model it needs: quasi-static flat Rayleigh fading with i.i.d. CN(0,1) gains, ML decoding with perfect receiver CSI, the power normalization that makes SNR/n_T the right per-antenna factor, or that r is the rank of the difference matrix. Without that normalization the constant SNR/(4 n_T) cannot be checked. A precise statement, proposed by a model: For a quasi-static flat-fading channel with n_T transmit and n_R receive antennas, i.i.d. CN(0,1) path gains, perfect CSI at the receiver and ML decoding, assume the codeword symbols are normalized so that each transmit antenna radiates average energy E_s/n_T, and let SNR = E_s/N_0. Let A = (X1−X2)(X1−X2)^* have rank r and nonzero eigenvalues λ_1,…,λ_r. Then P(X1→X2) ≤ ∏_{i=1}^r (1+λ_i SNR/(4n_T))^{−n_R} ≤ (∏_{i=1}^r λ_i)^{−n_R} (SNR/(4n_T))^{−r n_R}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`sum_eig`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/NormPosOfIsUnit.lean#L64). Descriptions are in the pack.

**A7:** For a 2 by n_R MIMO channel, the Alamouti space-time block code mapping two complex symbols s_1, s_2 to the 2 by 2 matrix [[s_1, -s_2^*], [s_2, s_1^*]] is proportional to a unitary matrix and achieves full diversity order 2 n_R with linear maximum-likelihood decoding.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The algebra is right: the code matrix X satisfies X^H X = (|s_1|^2+|s_2|^2) I, and ML detection decouples into per-symbol decisions after linear combining. But diversity order 2 n_R is only defined and only achieved under a fading model the statement never gives: quasi-static flat fading with independent Rayleigh paths across all 2 n_R antenna pairs, perfect CSI at the receiver, and symbols from a fixed finite constellation. With fully correlated fading, for example, the diversity order is only n_R or 1. A precise statement, proposed by a model: Assume a 2 by n_R channel with quasi-static flat fading, i.i.d. complex Gaussian (Rayleigh) path gains known at the receiver, and s_1, s_2 drawn from a fixed finite constellation. Then the Alamouti matrix X = [[s_1, -s_2^*], [s_2, s_1^*]] satisfies X^H X = (|s_1|^2+|s_2|^2) I_2. Maximum-likelihood detection reduces to separate symbol-by-symbol decisions after linear combining, and the code achieves diversity order 2 n_R. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (6): [`dm_UUh`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/CasimirCoefficients/DecMomentsA.lean#L51), [`dm_UhU`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/CasimirCoefficients/DecMomentsA.lean#L54), [`f1alg_unit_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/RealPlaceAnalysis/RealPlaceTaylor/MemUnitaryGroupIffMulConjTranspose.lean#L118), [`sum_normSq_apply_left_eq_one_of_conjTranspose_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSemisimpleRepresentationTprodChevalley.lean#L474) and 2 more. Descriptions are in the pack.

### Fading channel capacity

**B1:** For a flat-fading SISO channel y_i = h_i x_i + w_i with stationary ergodic fading h_i known at the receiver, unit-variance complex Gaussian noise w_i, and average power constraint P, the ergodic capacity is E[log(1 + P |h|^2)].

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The formula is the receiver-only CSI capacity, but the statement only says h_i is known at the receiver and does not exclude transmitter knowledge; with CSI at both ends the capacity is the larger water-filling value. It also omits that the noise is i.i.d. circularly symmetric and independent of the fading and the input. A precise statement, proposed by a model: For y_i = h_i x_i + w_i with stationary ergodic fading h_i known perfectly at the receiver but not at the transmitter, w_i i.i.d. CN(0,1) independent of the fading and the input, and average power constraint E|x_i|^2 ≤ P, the ergodic capacity is C = E[log(1 + P|h|^2)], achieved by i.i.d. CN(0,P) inputs. Not yet confirmed by a person of the field.

**B2:** With CSI at both ends, C = E[log(1 + P(h)|h|^2)] with P(h) = (1/gamma_0 - 1/|h|^2)^+ and E[P(h)] = P.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The water-filling formula is right in substance, but the statement leaves its setting undefined. It does not state that noise has unit variance, that the fading is stationary and ergodic, or that h is the channel gain and P the average power. The formula P(h)|h|^2 is only correct if noise variance is normalized to 1; otherwise |h|^2 must be replaced by |h|^2/N_0. It also does not say that gamma_0 is the cutoff threshold fixed by the power constraint. A precise statement, proposed by a model: For a flat-fading channel y = h x + n with n ~ CN(0, N_0), stationary ergodic fading gain h known to both transmitter and receiver, and average power constraint E[P(h)] <= P, the ergodic capacity is C = E[log2(1 + P(h)|h|^2/N_0)]. It is achieved by the water-filling allocation P(h) = (1/gamma_0 - N_0/|h|^2)^+, where the cutoff gamma_0 is chosen so that E[P(h)] = P. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`integral_le_of_ae_le_affine`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/IntegralLeOfAeLeAffine.lean#L42). Descriptions are in the pack.

**B3:** For any flat-fading SISO channel with receiver-side channel state information and unit-variance noise, the ergodic capacity E[log(1 + P |h|^2)] is at most log(1 + P E[|h|^2]), with equality if and only if |h|^2 is deterministic almost surely.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`integral_le_of_ae_le_affine`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/IntegralLeOfAeLeAffine.lean#L42), [`jensen_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSemisimpleRepresentationTprodChevalley.lean#L1188). Descriptions are in the pack.

**B4:** For a slow Rayleigh fading SISO channel y = h x + w with E[|h|^2] = 1, unit-variance noise, and SNR P, the outage probability at rate R is P(log(1 + P |h|^2) < R) = 1 - exp(-(2^R - 1)/P).

Answer: no match found.

**B5:** For Rayleigh fading, channel-inversion (zero-outage) capacity is zero, since E[1/|h|^2] is infinite.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`lintegral_complex_inv_pow`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/LintegralLeadingMinorFlagDensityPosDef.lean#L65). Descriptions are in the pack.

**B6:** The degraded broadcast capacity region uses R_k <= log(1 + alpha_k P/(N_k + P sum_{j>k} alpha_j)), with superposition coding where the stronger users cancel the weaker users' signals.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says the channel is Gaussian, never orders the noise variances N_k, and never defines the power fractions alpha_k. Under the usual labelling N_1 <= N_2 <= ... (user 1 strongest), the interference sum must run over j<k (stronger users not cancelled), so the sum over j>k is right only if users are indexed from weakest to strongest. The real-valued Gaussian formula in Cover and Thomas also carries a factor 1/2. A precise statement, proposed by a model: For the K-user Gaussian degraded broadcast channel Y_k = X + Z_k with power constraint P and noise variances N_1 <= ... <= N_K (user 1 strongest), the capacity region is the union over alpha_k >= 0 with sum_k alpha_k = 1 of the rate tuples with R_k <= (1/2) log(1 + alpha_k P/(N_k + P sum_{j<k} alpha_j)). It is achieved by superposition coding with successive decoding, where each user decodes and cancels the signals of all weaker (noisier) users and treats the stronger users' signals as noise; in the complex case the factor 1/2 is dropped. Not yet confirmed by a person of the field.

### Division algebra codes

**C1:** For a division algebra D, an injective ring homomorphism (a regular representation) phi: D -> M_n(C) gives phi(x) invertible for nonzero x, so any finite subset has full diversity.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`rank_eq_iff_isUnit_det`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/GL2/GJGlobalSingular.lean#L56). Descriptions are in the pack.

**C2:** The cyclic algebra of degree n is division if gamma^{k} is not a norm from E for any k = 1..., n-1 (sufficient; necessary and sufficient when n is prime).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The mathematics is right, but the symbols are not defined. The statement never introduces the base field F, the cyclic extension E/F of degree n with generator σ, or γ ∈ F*, and it does not say which norm N_{E/F} is meant or how the cyclic algebra is built from these data. A precise statement, proposed by a model: Let E/F be a cyclic Galois extension of degree n with Galois group generated by σ, let γ ∈ F*, and let A = (E/F, σ, γ) = E ⊕ eE ⊕ … ⊕ e^{n-1}E with e^n = γ and λe = eσ(λ) for λ ∈ E. If γ^k ∉ N_{E/F}(E*) for every k = 1, …, n−1, then A is a division algebra. When n is prime, A is a division algebra if and only if γ ∉ N_{E/F}(E*). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`exists_zmod_char_not_norm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/ProfiniteCohomology/LocalTateDuality/MainDefs.lean#L393), [`norm_eq_prod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/NormEqProd.lean#L229). Descriptions are in the pack.

**C3:** If A = (E/F, sigma, gamma) is a cyclic division algebra of degree n over a number field F, and O_E is the ring of integers of E with gamma in O_F without 0, then for any nonzero element x in the natural order O_E + e O_E + ... + e^{n-1} O_E, the reduced norm Nrd_{A/F}(x) is a nonzero element of O_F; in particular, when F = Q(i) or Q(omega), |Nrd_{A/F}(x)| >= 1.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`norm_mem_integer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/LocalFields/ExistsUnitFiltrationUnitsLeRangeNormUnits.lean#L102), [`one_le_abs_norm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/MinorIntegralityTorus.lean#L29), [`one_le_abs_norm_of_isIntegral`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/FinrankMulDiscrRpowLeSumSqOfMemTraceDual.lean#L65), [`one_le_abs_norm_of_ne_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/GlobalFields/TateThesis/TateThetaDecay.lean#L90) and 1 more. Descriptions are in the pack.

**C4:** Full-rate cyclic-division-algebra codes with non-vanishing determinant achieve the optimal DMT for all n_R (Elia et al.), though the DMT holds for the code's lattice-style construction.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The theorem is true in spirit, but the statement leaves out what it needs. It does not define n_T or the block length T = n_T. It does not say the information symbols are QAM (or HEX) points with SNR-dependent scaling, or that the result assumes ML decoding over the quasi-static Rayleigh channel. The trailing clause "though the DMT holds for the code's lattice-style construction" is too vague to be checked. A precise statement, proposed by a model: Consider a quasi-static Rayleigh-fading n_T x n_R MIMO channel. Let a space-time code have block length T = n_T and be built from a cyclic division algebra of degree n_T over Q(i) (or Q(ω)), with n_T^2 QAM (or HEX) information symbols per codeword (full rate) and the non-vanishing determinant property. Under ML decoding this code achieves the optimal Zheng–Tse diversity-multiplexing tradeoff d*(r) for every number of receive antennas n_R. Not yet confirmed by a person of the field.

**C5:** For every positive integer n, there exists a cyclic division algebra of degree n over Q(i) (and over Q(omega)), which yields a full-rate, full-diversity n by n space-time code with non-vanishing determinant.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_eq_pow_finrank_mul_norm_of_norm_eq_cyclic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/HasseNormPrincipleOfIsCyclic.lean#L558), [`winlx_step`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Layerex.lean#L49). Descriptions are in the pack.

**C6:** Every finite division ring is a field.

Answer: no match found.

### Lattice codes

**D1:** A lattice sequence exists with vanishing error probability if V^{2/n} > 2 pi e sigma^2 (Poltyrev); no such sequence exists if V^{2/n} < 2 pi e sigma^2.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The result is right in substance, but the setting and symbols are never defined. V (the fundamental-cell volume of the n-dimensional lattice), σ² (the noise variance per dimension) and the unconstrained AWGN model with ML decoding are not stated. It is also unclear how the condition on V^{2/n} is to hold along a sequence whose dimension n goes to infinity. A precise statement, proposed by a model: For the unconstrained AWGN channel y = x + z with x in an n-dimensional lattice Λ_n and z ~ N(0, σ²I_n), let V(Λ_n) be the volume of a fundamental cell. For any fixed μ > 1 there exist lattices Λ_n with V(Λ_n)^{2/n} = 2πeσ²μ whose ML decoding error probability tends to 0 as n → ∞. Conversely, if V(Λ_n)^{2/n} ≤ 2πeσ²μ for a fixed μ < 1, the error probability is bounded away from 0, and in fact tends to 1. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239), [`hermite1_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/RealGroupAnalysis/GaussianProducts/HatFock.lean#L208). Descriptions are in the pack.

**D2:** For the power-constrained AWGN channel y = x + w with power constraint P and noise variance N, there exists a sequence of nested lattice codes (Lambda_c subset Lambda_s) with lattice decoding that achieves the capacity (1/2) log(1 + P/N).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out the ingredients that make the Erez–Zamir result work: MMSE scaling of the received signal by α = P/(P+N), a dither, and a shaping lattice that is good for quantization while the fine lattice is good for AWGN coding. Plain Euclidean lattice decoding of y is known to reach only (1/2) log(P/N). The lattices are also undefined, and the inclusion as written (Λ_c ⊂ Λ_s) appears reversed: the coarse shaping lattice must lie inside the fine coding lattice. A precise statement, proposed by a model: For the AWGN channel y = x + w with input power P and noise variance N, there exist nested lattice pairs Λ_s ⊂ Λ_c ⊂ R^n. Here the coarse shaping lattice Λ_s has second moment P and is Rogers-good and good for quantization, and the fine coding lattice Λ_c is Poltyrev-good. Transmitting x = [c − u] mod Λ_s with a dither u, and decoding by lattice decoding of [αy + u] mod Λ_s with α = P/(P+N), achieves every rate below (1/2) log(1 + P/N) with error probability tending to zero as n → ∞. Not yet confirmed by a person of the field.

**D3:** Minkowski: a convex body symmetric about the origin with vol(K) > 2^n det(Lambda) contains a nonzero lattice point.

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what n and Lambda are. The theorem needs Lambda to be a full-rank lattice in R^n, with K a convex body in the same R^n, and "lattice point" must mean a point of Lambda. If Lambda has rank less than n, the claim fails: in R^2 take Lambda = Z e1 and the box |x|<0.4, |y|<100, which has area 80 > 4 but contains no nonzero point of Lambda. A precise statement, proposed by a model: Let Lambda be a full-rank lattice in R^n with covolume det(Lambda), and let K ⊂ R^n be a convex set symmetric about the origin. If vol(K) > 2^n det(Lambda), then K contains a nonzero point of Lambda. If K is also compact, the conclusion holds under vol(K) ≥ 2^n det(Lambda). Not yet confirmed by a person of the field.

- [`exists_short_vector_minkowski`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleyDegreeNondegeneracy/FamilyGenusBoundOfSiegelRatio.lean#L1239) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let N be a positive integer, Λ a discrete full-rank lattice in N-dimensional Euclidean space, and R a nonnegative real number. If Rⁿ (√π)ⁿ/Γ(N/2 + 1), with n = N, is strictly greater than 2ⁿ times the covolume of Λ, then Λ contains a nonzero vector of Euclidean norm strictly less than R.
- [`gtA_mink_pi_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/TransferenceA.lean#L26) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let n be a natural number, B a basis of ℝⁿ, and t a positive real number. If the absolute determinant of the matrix formed by the basis vectors is less than tⁿ, then their integer span contains a nonzero vector x whose supremum norm is less than t.
- [`hmk_box`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/AdelicClassFiniteness/HmkFactor.lean#L36) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let N be a positive integer and B a real N × N matrix with nonzero determinant. Then there exists a nonzero integer vector c of length N such that every coordinate of Bc has absolute value at most 2|det B|^(1/N).
- [`measure_le_two_pow_mul_covolume`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L22) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let E be a finite-dimensional real normed vector space with its Borel σ-algebra, L a discrete lattice spanning E, and μ an additive Haar measure on E. If s is a convex subset of E symmetric about the origin and contains no nonzero point of L, then μ(s) is at most 2^(dim E) times the covolume of L with respect to μ.
- [`minkowski_linear_forms`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsShortOfTraceDet.lean#L72) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` in Mathlib as a more general fact (not certified)): Let A be a nonsingular real square matrix whose rows and columns are indexed by a finite set I, and let t > 0 satisfy |det A| < t^|I|. Then there is a nonzero integer vector z indexed by I such that every entry of the row vector zA has absolute value less than t.
- Lemmas that a proof could use (2): [`covolume_le_sum_volume_of_cover`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/RegulatorLeSumSmallIdealsInClass.lean#L38), [`volume_ball_half_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PMinkowskiCount.lean#L47). Descriptions are in the pack.

**D4:** Siegel mean value theorem: the average of sum over nonzero lattice points of f over unimodular lattices is the integral of f, giving lattices with density at least zeta(n)/2^{n-1}.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement combines two facts: Siegel's mean value theorem and the Minkowski–Hlawka bound. It also omits the hypotheses: n ≥ 2, f Riemann-integrable (e.g. bounded with compact support), and averaging with respect to the normalized Haar probability measure on SL_n(R)/SL_n(Z). Moreover, the ζ(n) factor does not follow from the stated sum over all nonzero points; it needs the version over primitive points, whose average is ∫f/ζ(n). The stated sum only yields a density of 2^{1-n}. A precise statement, proposed by a model: Siegel: for n ≥ 2 and f: R^n → R Riemann-integrable with compact support, ∫ Σ_{v∈Λ\\{0}} f(v) dμ(Λ) = ∫_{R^n} f(x) dx, where μ is the Haar probability measure on the space SL_n(R)/SL_n(Z) of unimodular lattices. Restricting the sum to primitive vectors gives the average ∫f/ζ(n), and applying this to the indicator of a ball yields Minkowski–Hlawka: for n ≥ 2 there exist lattice sphere packings in R^n with density at least ζ(n)/2^{n-1}. Not yet confirmed by a person of the field.

**D5:** The ML error probability is at most the union bound, the sum over nonzero x of Q(||x||/(2 sigma)).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what x ranges over (nonzero points of a lattice Λ used as an infinite constellation), what channel or noise is assumed (AWGN with variance σ² per real dimension), or that Q is the Gaussian tail function. Without these, 'the ML error probability' and the sum have no fixed meaning. A precise statement, proposed by a model: Let Λ ⊂ R^n be a lattice used over an AWGN channel y = λ + z with z ~ N(0, σ² I_n), and let Q(t) = P(N(0,1) > t). Then the probability that maximum-likelihood (nearest-lattice-point) decoding errs satisfies P_e ≤ Σ_{x ∈ Λ, x ≠ 0} Q(||x||/(2σ)), and the sum may be restricted to the Voronoi-relevant vectors of Λ. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`gaussian_sum_of_counting`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ThetaAverageExpectedCount.lean#L235). Descriptions are in the pack.

**D6:** G(Lambda) >= G(B_n) and G(B_n) -> 1/(2 pi e) as n -> infinity.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines G (normalized second moment), Lambda or B_n, and never says that Lambda has the same dimension n as the ball. Without that link the inequality can fail: E8 has G ≈ 0.0717, which is less than G(B_1) = 1/12. It also joins two separate facts in one line. A precise statement, proposed by a model: Let G(·) denote the normalized second moment, G(Λ) = (1/n)∫_V ||x||² dx / V(Λ)^{1+2/n}, where V is the Voronoi cell of Λ and V(Λ) its volume. For every lattice Λ in R^n, G(Λ) ≥ G(B_n), where B_n is the n-dimensional Euclidean ball (with G(B_n) computed by the same formula). Moreover, G(B_n) decreases to 1/(2πe) as n → ∞. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`two_pow_div_volume_unitBall_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean#L140). Descriptions are in the pack.

### Gaussian mimo broadcast

**R1:** The MIMO broadcast channel capacity region is achieved by dirty-paper coding and equals the union of dual MAC regions.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The phrase "union of dual MAC regions" is never defined: it should be the union of the transposed-channel MAC capacity regions over user powers summing to P. The statement also omits that the channel is Gaussian with a total-power (or covariance) constraint; under per-antenna power constraints the plain sum-power duality does not apply as stated. A precise statement, proposed by a model: For the Gaussian MIMO broadcast channel y_k = H_k x + z_k with z_k ~ CN(0, I) and total power constraint tr(E[xx^H]) ≤ P, the capacity region equals the dirty-paper coding region (Weingarten–Steinberg–Shamai 2006). By uplink–downlink duality, this region equals the union, over user powers P_1 + ... + P_K = P, of the capacity regions of the dual Gaussian MAC with channel matrices H_k^H and individual power constraints P_k. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exists_normalizer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/SiegelWeilProof/HolomorphicContinuation/GlobalGaussLaws/SplitB.lean#L111). Descriptions are in the pack.

### Mmse-gdfe lattice decoding

**R2:** Lattice decoding with MMSE-GDFE achieves the optimal DMT for any n_R.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out what El Gamal–Caire–Damen actually require. The result holds for a suitably chosen (random, dithered, nested) LAST code ensemble on the coherent quasi-static Rayleigh-fading n_T×n_R MIMO channel with CSI at the receiver, with block length T ≥ n_T+n_R−1, and not for arbitrary lattice codes. As written, the code, channel model and block-length condition are all unspecified. A precise statement, proposed by a model: For the coherent quasi-static Rayleigh-fading n_T×n_R MIMO channel with perfect CSI at the receiver and block length T ≥ n_T+n_R−1, there exist (random, dithered, nested) lattice space-time (LAST) codes such that MMSE-GDFE front-end lattice decoding achieves the optimal Zheng–Tse diversity-multiplexing tradeoff d*(r) for all n_T, n_R and 0 ≤ r ≤ min(n_T,n_R). Not yet confirmed by a person of the field.

### Sphere decoding

**R3:** Sphere decoding solves the ML closest-point problem with expected complexity polynomial at high SNR.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Under the Hassibi-Vikalo model (i.i.d. Gaussian channel and noise, radius chosen from the noise statistics), the expected complexity is not polynomial in the dimension at any fixed SNR, however high. It is exponential in the dimension m, with an exponent that shrinks as SNR grows. Hassibi-Vikalo show only that over a range of practical dimensions and SNRs the expected flop count behaves like a low-order polynomial (often roughly cubic); the statement also never says what the complexity is polynomial in. A precise statement, proposed by a model: For y = Hs + v with H having i.i.d. Gaussian entries, Gaussian noise, and a sphere radius chosen so the transmitted point lies inside with high probability, the expected complexity of sphere decoding can be computed in closed form. Over a wide range of SNRs and moderate dimensions it is well approximated by a low-order polynomial (often roughly cubic) in the dimension. For any fixed SNR, however, it grows exponentially in the dimension, with an exponent that decreases as SNR increases. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`babai`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/BabaiCovering.lean#L20), [`gaussian_sum_of_counting`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ThetaAverageExpectedCount.lean#L235). Descriptions are in the pack.

### Rank criterion

**R4:** Full diversity n_T n_R requires every nonzero difference X1-X2 to have full rank n_T.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say what X1, X2, n_T and n_R are, and it omits the channel model under which the rank criterion holds. It needs distinct n_T×T codeword matrices, quasi-static flat Rayleigh fading that is i.i.d. across antenna pairs, and the pairwise error probability under ML decoding at high SNR. A precise statement, proposed by a model: Consider a space-time code whose codewords are n_T×T matrices (T ≥ n_T), sent over a quasi-static flat-fading channel with i.i.d. CN(0,1) gains between the n_T transmit and n_R receive antennas, with ML decoding. The code achieves the maximum diversity order n_T n_R if and only if the difference X1−X2 of every pair of distinct codewords has rank n_T. More generally, the diversity order equals n_R times the minimum rank of X1−X2 over all such pairs. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`exists_gl_eq_mul_of_rank`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/LocallyConstantCoinvariants/LocConstChar.lean#L141), [`rank_eq_iff_isUnit_det`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/GL2/GJGlobalSingular.lean#L56), [`rank_ne_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/EigenKillSet.lean#L93), [`rank_ne_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/SmallCones/FormSwapZero.lean#L86). Descriptions are in the pack.

### Wiener-khinchin capacity

**R5:** Capacity of a Gaussian channel with colored noise or ISI is given by water-filling over the spectrum.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It gives no input power constraint, no model (stationary Gaussian noise with known PSD N(f), known LTI filter H(f)), and no capacity formula or water level. 'Given by water-filling over the spectrum' names a method rather than stating a result. A precise statement, proposed by a model: For a time-invariant channel Y = h*X + Z with known frequency response H(f), stationary Gaussian noise Z with power spectral density N(f), and average input power constraint P, the capacity (per unit time, real-valued signals) is C = (1/2)∫ log2(1 + (ν − N(f)/|H(f)|^2)^+ |H(f)|^2/N(f)) df. The water level ν is chosen so that ∫ (ν − N(f)/|H(f)|^2)^+ df = P, and capacity is achieved by Gaussian input with PSD (ν − N(f)/|H(f)|^2)^+. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51). Descriptions are in the pack.
