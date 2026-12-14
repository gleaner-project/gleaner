# What the proof holds for information theory

**In short:** Of the 30 facts on this list, the proof holds a full statement for 1 and a special case for 0. For 11 it holds only general lemmas, and for 18 no match was found. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 0 | 1 |
| only a lemma that a proof of it could use | 11 | 19 |
| no match found | 18 | 9 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Information measures | 5 | 0 | 0 | 1 | 4 |
| Information inequalities | 7 | 0 | 0 | 4 | 3 |
| Source coding | 4 | 0 | 0 | 1 | 3 |
| Channel coding | 4 | 0 | 0 | 2 | 2 |
| Rate-distortion theory | 1 | 0 | 0 | 0 | 1 |
| Large deviations | 2 | 0 | 0 | 0 | 2 |
| Method of types | 2 | 1 | 0 | 1 | 0 |
| Data processing inequality | 1 | 0 | 0 | 0 | 1 |
| Convexity of information measures | 1 | 0 | 0 | 1 | 0 |
| Channel capacity converse | 1 | 0 | 0 | 1 | 0 |
| Source-channel separation | 1 | 0 | 0 | 0 | 1 |
| Gaussian rate-distortion | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/information-theory.needs.json` and `packs/information-theory.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+information-theory%3A+); the form asks for the same three things.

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

One of the two models named 6 more; they are in `packs/information-theory.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| E4 | [`card_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/PublishedTheorems/JacquetShalikaRigidity/JacquetShalikaRigidity.lean#L1039) | full statement | read against the Lean statement | not found in the base library by the checks | yes |
| E4 | [`chiPAux_card_adt_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/GeometryOfNumbers/SphericalMonomials/ChiPSt.lean#L68) | full statement | read against the Lean statement | not found in the base library by the checks | yes |
| E4 | [`natCard_degree_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CoherentCohomologyProofs/MonomialCountAndBinomialEstimates.lean#L27) | special case | read against the Lean statement | in the base library: follows in a few lines from `Sym.card_sym_eq_multichoose` (a proof compiled) | no |

## Every fact on the list

### Information measures

**A1:** For any two discrete probability distributions P and Q on the same finite or countable alphabet, the Kullback-Leibler divergence D(P || Q) is non-negative, and equals zero if and only if P equals Q.

Answer: no match found.

**A2:** For any n discrete random variables X_1, ..., X_n with finite entropies, the joint entropy H(X_1, ..., X_n) equals the sum from i = 1 to n of the conditional entropies H(X_i | X_1, ..., X_{i-1}).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`sum_diff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CountTypedOfVolumeStep.lean#L1346), [`telescope`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/HasSignatureComplement.lean#L20). Descriptions are in the pack.

**A3:** For any two discrete random variables X and Y with finite entropies, the conditional entropy H(X | Y) is less than or equal to H(X), with equality if and only if X and Y are independent.

Answer: no match found.

**A4:** If three random variables X, Y, Z form a Markov chain X -> Y -> Z, then the mutual information satisfies I(X; Z) <= I(X; Y) and I(X; Z) <= I(Y; Z).

Answer: no match found.

**A5:** For any random variables X_1, ..., X_n and Y, the mutual information I(X_1, ..., X_n; Y) equals the sum from i = 1 to n of I(X_i; Y | X_1, ..., X_{i-1}).

Answer: no match found.

### Information inequalities

**B1:** For any non-negative real numbers a_1, ..., a_n and b_1, ..., b_n, the sum over i of a_i log(a_i / b_i) is greater than or equal to (sum_i a_i) log((sum_i a_i) / (sum_i b_i)), with equality if and only if a_i / b_i is constant across all i.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. With non-negative (possibly zero) entries, terms such as 0·log(0/0) and a·log(a/0) are undefined, and the statement does not give the conventions that make the inequality meaningful. The equality condition 'a_i/b_i constant' is also ill-defined when a_i = b_i = 0. For example, a = (1,0), b = (1,0) gives equality (0 = 0), yet the ratios 1 and 0/0 are not a constant. A precise statement, proposed by a model: Use the conventions 0·log(0/b) = 0 for b ≥ 0 and a·log(a/0) = +∞ for a > 0. Then for non-negative a_1,…,a_n and b_1,…,b_n, Σ a_i log(a_i/b_i) ≥ (Σ a_i) log(Σ a_i / Σ b_i). For positive a_i and b_i, equality holds if and only if a_i/b_i is the same for all i; with zero entries allowed, the condition is that a_i = c·b_i for all i with some constant c. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`jensen_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSemisimpleRepresentationTprodChevalley.lean#L1188), [`log_sum_ineq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Intersections/RegularizedCurvature.lean#L188), [`mul_log_mul_le_add_mul_log`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TorusSplitting/NormProdSumThetaLeExpTorusStatement.lean#L36). Descriptions are in the pack.

**B2:** Fano's inequality: H(X|Y) <= H_b(P_e) + P_e log_2(M-1), where X takes values in a finite alphabet of size M and P_e = P(X_hat(Y) != X).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The bound with log_2(M-1) needs the estimator X_hat(Y) to take values in the alphabet of X. The statement places no restriction on the range of X_hat, and without it the inequality can fail. For an arbitrary estimator only the weaker bound with log_2 M holds. A precise statement, proposed by a model: Let X take values in a finite set 𝒳 with |𝒳| = M ≥ 2, and let X_hat = g(Y) for some function g: 𝒴 → 𝒳 (or let X → Y → X_hat be a Markov chain with X_hat taking values in 𝒳). With P_e = P(X_hat ≠ X) and H_b the binary entropy in bits, H(X|Y) ≤ H_b(P_e) + P_e log_2(M−1). If X_hat may take values outside 𝒳, one has instead H(X|Y) ≤ H_b(P_e) + P_e log_2 M. Not yet confirmed by a person of the field.

**B3:** For any two probability distributions P and Q on the same measurable space, the total variation distance d_TV(P, Q) satisfies d_TV(P, Q) <= sqrt(D(P || Q) / 2), where D(P || Q) is the Kullback-Leibler divergence in nats.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`cs_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/CompactLocalSets/SLocOf.lean#L202), [`lintegral_mul_le_sqrt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeesawFubiniTwoLiftsModerateGrowthKernels.lean#L35), [`primed_lintegral_sq_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/L2DbarEstimates/HormanderEstimate/HStatementOf.lean#L1242). Descriptions are in the pack.

**B4:** For any two probability distributions P and Q on the same measurable space, the total variation distance satisfies d_TV(P, Q) <= sqrt(1 - exp(-D(P || Q))), where D(P || Q) is the Kullback-Leibler divergence in nats.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`cs_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/CompactLocalSets/SLocOf.lean#L202). Descriptions are in the pack.

**B5:** For independent X, Y in R^n with finite differential entropies, N(X) = exp(2h(X)/n)/(2 pi e) satisfies N(X+Y) >= N(X) + N(Y) (entropy power inequality), with equality iff X and Y are Gaussian with proportional covariances.

Answer: no match found.

**B6:** Let X_1, ..., X_n be discrete random variables with finite entropies, and let S_1, ..., S_m be subsets of {1, ..., n} such that every element i in {1, ..., n} belongs to at least k of the subsets. Then k H(X_1, ..., X_n) <= sum_{j=1}^m H(X_{S_j}).

Answer: no match found.

**B7:** Among all continuous random vectors X in R^n with a given covariance matrix K, the differential entropy h(X) is maximized by the multivariate normal distribution with covariance K, achieving h(X) = (1/2) log((2 pi e)^n det(K)).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`integral_gaussian`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/IntegralComplexGaussianPosDefHermitianPart.lean#L113), [`lintegral_exp_neg_quadratic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/LintegralLintegralNormSqRiemannTheta.lean#L59). Descriptions are in the pack.

### Source coding

**C1:** If X_1, X_2, ... are independent and identically distributed discrete random variables with finite entropy H(X), then -(1/n) log p(X_1, ..., X_n) converges in probability to H(X) as n tends to infinity.

Answer: no match found.

**C2:** For any uniquely decodable code over an alphabet of size D with codeword lengths l_1, ..., l_m, the sum over i of D^(-l_i) is at most 1; conversely, if a sequence of positive integers l_1, ..., l_m satisfies this inequality, there exists a prefix-free code with those codeword lengths.

Answer: no match found.

**C3:** For an i.i.d. source with entropy H, for any R > H there exist block codes of rate at most R with error probability tending to 0; for any R < H every sequence of codes has error probability tending to 1.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The converse clause never says the codes have rate at most R, so as literally read it covers every code, including the identity code with zero error. The statement also leaves 'block code' and 'error probability' unspecified: it should say fixed-length codes, a finite alphabet (or at least finite entropy), and that rate and H use the same logarithm base. A precise statement, proposed by a model: Let X_1, X_2, ... be i.i.d. on a finite alphabet with entropy H (bits). For any R > H there exist fixed-length block codes mapping X^n to {0,1}^{⌈nR⌉} whose decoding error probability tends to 0 as n→∞. Conversely, for any R < H, every sequence of fixed-length codes with at most 2^{nR} codewords has error probability tending to 1 (strong converse). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`tendsto_of_squeeze`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalSiegelWeilUnramifiedMeasureStatement.lean#L242). Descriptions are in the pack.

**C4:** For any discrete random variable X with entropy H_D(X) in base D, the minimum expected codeword length L* of a prefix-free code over a D-ary alphabet satisfies H_D(X) <= L* < H_D(X) + 1.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement covers every discrete random variable, including those with countably infinite support and infinite entropy. In that case H_D(X) = L* = ∞, so the strict upper bound L* < H_D(X) + 1 fails. The statement needs a finite alphabet, or at least H_D(X) < ∞. A precise statement, proposed by a model: Let X be a random variable on a finite (or countable) alphabet with finite entropy H_D(X), and let D ≥ 2. Then the minimum expected codeword length L* over all prefix-free (or uniquely decodable) D-ary codes for X satisfies H_D(X) ≤ L* < H_D(X) + 1. Not yet confirmed by a person of the field.

### Channel coding

**D1:** For a DMC with capacity C = max I(X;Y), every rate R < C is achievable with maximal error probability tending to 0; any sequence of codes with rate R > C has error probability bounded away from 0 (strong converse).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The converse is mislabelled. Error probability 'bounded away from 0' for R > C is the weak converse (P_e ≥ 1 − C/R − o(1)), while the strong converse for a DMC says the error probability tends to 1. As written, the statement names one theorem but asserts a weaker one. A precise statement, proposed by a model: For a discrete memoryless channel with capacity C = max_{p(x)} I(X;Y), every rate R < C is achievable with maximal error probability tending to 0. Conversely, for any sequence of (2^{nR}, n) codes with R > C, the average error probability tends to 1 as n → ∞ (strong converse), and in particular it is bounded away from 0 (weak converse). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`tendsto_of_squeeze`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalSiegelWeilUnramifiedMeasureStatement.lean#L242). Descriptions are in the pack.

**D2:** For an additive white Gaussian noise channel with bandwidth B, average signal power P, and noise power spectral density N_0, the channel capacity in bits per second is C = B log_2(1 + P / (N_0 B)).

Answer: no match found.

**D3:** For a binary symmetric channel with crossover probability p in [0, 1], the channel capacity in bits per channel use is C = 1 - H_b(p), where H_b is the binary entropy function.

Answer: no match found.

**D4:** A DMS with entropy rate H can be sent over a DMC with capacity C with vanishing error if H < C; conversely, vanishing error requires H <= C.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says how source symbols map to channel uses. The condition H < C compares entropy per source symbol with capacity per channel use, so it only makes sense if exactly one source symbol is sent per channel use (k source symbols over n uses, with k = n), or if both quantities are expressed per unit time. As written, the rate-matching assumption is missing and the comparison is not well defined. A precise statement, proposed by a model: Let a discrete memoryless source with entropy H (bits per source symbol) be transmitted over a discrete memoryless channel with capacity C (bits per channel use), using block codes that map n source symbols to n channel uses. If H < C, there exist such codes whose probability of error tends to 0 as n tends to infinity. Conversely, if codes with error probability tending to 0 exist, then H <= C. (More generally, with k source symbols per n channel uses, the condition is kH < nC.) Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`limit_lam`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GenericRegularity/CombinedBoundAtTrivialValuationsOfCharts.lean#L426), [`tendsto_of_squeeze`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalSiegelWeilUnramifiedMeasureStatement.lean#L242). Descriptions are in the pack.

### Rate-distortion theory

**E1:** For an independent and identically distributed source X and a bounded single-letter distortion measure d(x, x_hat), the minimum achievable rate R(D) at expected distortion at most D is given by the minimum of I(X; X_hat) over all conditional distributions p(x_hat | x) such that E[d(X, X_hat)] <= D.

Answer: no match found.

### Large deviations

**E2:** Sanov's theorem: for a set E of distributions on a finite alphabet equal to the closure of its interior, (1/n) log Q^n(P_n in E) -> -inf_{P in E} D(P||Q).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The closure-of-interior condition gives the limit only when Q has full support (or when E is the closure of its interior relative to the face of distributions supported on supp Q). Without that assumption, every interior point of E can have infinite divergence, while the infimum is attained at a boundary point on the face that no empirical type reaches. A precise statement, proposed by a model: Let X_1,…,X_n be i.i.d. ~ Q on a finite alphabet with Q(x)>0 for all x, let P_n be the empirical distribution, and let E be a set of distributions equal to the closure of its interior (in the simplex). Then (1/n) log Q^n(P_n ∈ E) → −inf_{P∈E} D(P||Q). Not yet confirmed by a person of the field.

**E3:** Chernoff-Stein lemma: if alpha_n <= epsilon for epsilon in (0,1), then lim -(1/n) log beta_n = D(P_1||P_2), where beta_n is the minimum Type II error.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never sets up the problem. It does not say that X_1,...,X_n are i.i.d., what P_1 and P_2 are (the distributions under H_1 and H_2), or what alpha_n is. It also fails to say that beta_n is minimized over all tests whose Type I error is at most epsilon, and it omits the finiteness assumption D(P_1||P_2) < infinity that Cover and Thomas state. A precise statement, proposed by a model: Let X_1,...,X_n be i.i.d. ~ Q, and test H_1: Q = P_1 against H_2: Q = P_2, where D(P_1||P_2) < infinity. For an acceptance region A_n, let alpha_n = P_1^n(A_n^c) and beta_n = P_2^n(A_n), and for epsilon in (0,1/2) let beta_n^epsilon = min{ beta_n : A_n with alpha_n < epsilon }. Then lim_{n→∞} (1/n) log beta_n^epsilon = -D(P_1||P_2). In fact this holds for every epsilon in (0,1). Not yet confirmed by a person of the field.

### Method of types

**E4:** For sequences of length n over a finite alphabet of size |X|, the number of distinct empirical distributions (type classes) is at most (n + 1)^|X|.

Answer: a full statement.

- [`card_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/PublishedTheorems/JacquetShalikaRigidity/JacquetShalikaRigidity.lean#L1039) (a full statement; read against the Lean statement; not found in the base library by the checks): For natural numbers m and p, the number of ordered m-tuples of natural numbers whose entries sum to p is at most (p + 1) raised to the power m.
- [`chiPAux_card_adt_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/GeometryOfNumbers/SphericalMonomials/ChiPSt.lean#L68) (a full statement; read against the Lean statement; not found in the base library by the checks): For natural numbers k and m, the set of (k+1)-tuples of natural numbers whose entries sum to m has at most (m+1)^k elements.
- [`natCard_degree_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CoherentCohomologyProofs/MonomialCountAndBinomialEstimates.lean#L27) (a special case; read against the Lean statement; in the base library: follows in a few lines from `Sym.card_sym_eq_multichoose` (a proof compiled)): For a finite set σ and a natural number a, the number of finitely supported functions from σ to the natural numbers whose total sum (degree) equals a is the binomial coefficient of a + |σ| − 1 choose a.
- Lemmas that a proof could use (1): [`ncard_degree_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CoherentCohomologyProofs/MonomialCountAndBinomialEstimates.lean#L21). Descriptions are in the pack.

**E5:** For independent and identically distributed sequences of length n drawn from a distribution Q on a finite alphabet, the probability Q^n(T(P)) of the type class T(P) of empirical distribution P satisfies (n + 1)^(-|X|) exp(-n D(P || Q)) <= Q^n(T(P)) <= exp(-n D(P || Q)).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`card_fiber`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IrreducibleSubquotientCuspidalPermutation.lean#L27), [`card_fiber_eq_count`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L145). Descriptions are in the pack.

### Data processing inequality

**R1:** For any channel (kernel) applied to both P and Q, D(P||Q) does not increase; likewise I(X;Z) <= I(X;Y) under processing.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The mutual-information part never states the hypothesis it needs: X → Y → Z must form a Markov chain, i.e. Z is generated from Y alone and is conditionally independent of X given Y. 'Under processing' is too vague to check, and the statement also packs two separate inequalities into one item. A precise statement, proposed by a model: If P_Y = W∘P_X and Q_Y = W∘Q_X for the same Markov kernel W, then D(P_Y||Q_Y) ≤ D(P_X||Q_X). Separately, if X → Y → Z is a Markov chain (Z depends on X only through Y), then I(X;Z) ≤ I(X;Y). Not yet confirmed by a person of the field.

### Convexity of information measures

**R2:** D(P||Q) is jointly convex in (P,Q); I(X;Y) is concave in p(x) for fixed p(y|x) and convex in p(y|x) for fixed p(x).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Each claim is true, but the statement packs separate theorems into one entry: joint convexity of relative entropy (Cover & Thomas Thm 2.7.2) and the concavity/convexity of mutual information (Thm 2.7.4). It also leaves the setting implicit: distributions on a common finite alphabet, and the ranges over which convexity is taken. A precise statement, proposed by a model: (1) For probability mass functions on a common finite alphabet, D(P||Q) is convex in the pair (P,Q): D(λP1+(1−λ)P2 || λQ1+(1−λ)Q2) ≤ λD(P1||Q1)+(1−λ)D(P2||Q2) for 0≤λ≤1. (2) For (X,Y) with joint pmf p(x)p(y|x) on finite alphabets, I(X;Y) is a concave function of p(x) for fixed p(y|x), and a convex function of p(y|x) for fixed p(x). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`jensen_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSemisimpleRepresentationTprodChevalley.lean#L1188), [`log_sum_ineq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Intersections/RegularizedCurvature.lean#L188). Descriptions are in the pack.

### Channel capacity converse

**R3:** Fano plus data processing give n R <= n C + 1 + P_e n R, hence P_e is bounded away from 0 if R > C.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The inequality and its conclusion are right, but the statement is a proof sketch. It never defines n, R, C or P_e, and it leaves out the setup: a discrete memoryless channel, W uniform over 2^{nR} messages, P_e the average error probability. It also does not say that 'bounded away from 0' means P_e ≥ 1 − C/R − 1/(nR), which is a positive bound only for large n. A precise statement, proposed by a model: For a discrete memoryless channel with capacity C, let W be uniform over 2^{nR} messages and consider any (2^{nR}, n) code, with or without feedback, with average error probability P_e^{(n)}. Fano's inequality and the data-processing inequality give nR ≤ 1 + P_e^{(n)} nR + nC, so P_e^{(n)} ≥ 1 − C/R − 1/(nR). Hence if R > C, then liminf_{n→∞} P_e^{(n)} ≥ 1 − C/R > 0. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`integral_le_of_ae_le_affine`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/IntegralLeOfAeLeAffine.lean#L42), [`limit_lam`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GenericRegularity/CombinedBoundAtTrivialValuationsOfCharts.lean#L426). Descriptions are in the pack.

### Source-channel separation

**R4:** Separate source and channel coding is optimal for a DMS over a DMC.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says in what sense separation is 'optimal'. It holds only in the asymptotic sense of which sources can be sent reliably at all. It fails for error exponents and at finite blocklength, where joint source-channel coding can do strictly better. The statement also omits the condition H < C and the matching of source and channel rates. A precise statement, proposed by a model: Let a discrete memoryless source V with entropy H(V) be sent over a discrete memoryless channel of capacity C, one source symbol per channel use. If H(V) < C, a separate source code and channel code achieve arbitrarily small error probability as the block length grows. If H(V) > C, no code of any kind, joint or separate, drives the error probability to zero. So separation loses nothing in the asymptotic reliable-transmission sense; the lossy analogue holds with R(D) in place of H(V). Not yet confirmed by a person of the field.

### Gaussian rate-distortion

**R5:** For a Gaussian N(0, sigma^2) source with squared-error distortion, R(D) = (1/2) log(sigma^2/D) for 0 < D <= sigma^2.

Answer: no match found.
