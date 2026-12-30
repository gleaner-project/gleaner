# What the proof holds for network science and spectral graph theory

**In short:** The proof holds no theorem that states a fact of this list in full or as a special case, when both judging models have to agree. For 13 of the 30 facts it holds general lemmas that a proof of the fact could use, and for 17 no match was found. Candidates that only one of the two models accepted are left off this page, because a single model is wrong too often; they are in the pack, marked. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 0 | 3 |
| only a lemma that a proof of it could use | 13 | 15 |
| no match found | 17 | 12 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Eigenvalues of graphs | 7 | 0 | 0 | 5 | 2 |
| Random walks and mixing | 6 | 0 | 0 | 3 | 3 |
| Expanders | 6 | 0 | 0 | 1 | 5 |
| Flows and cuts | 6 | 0 | 0 | 1 | 5 |
| Cheeger for graphs | 1 | 0 | 0 | 0 | 1 |
| Mixing time | 1 | 0 | 0 | 0 | 1 |
| Matrix-tree theorem | 1 | 0 | 0 | 1 | 0 |
| Interlacing and hoffman | 1 | 0 | 0 | 1 | 0 |
| Sparsifiers | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/networks.needs.json` and `packs/networks.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+networks%3A+); the form asks for the same three things.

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

One of the two models named 4 more; they are in `packs/networks.route.jsonl`.

## Facts with a full statement or a special case

None.

## Every fact on the list

### Eigenvalues of graphs

**A1:** For connected G, lambda_1 is simple with a strictly positive eigenvector, and average degree <= lambda_1 <= d_max, with equality on either side iff G is regular. (d_min <= lambda_1 holds, but average degree is the sharper bound.)

Answer: no match found.

**A2:** A connected graph G is bipartite iff its adjacency spectrum is symmetric about 0 (equivalently -lambda_1 is an eigenvalue).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`eq_eigenvectors_mul_diagonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HeightKernels/AssemblyAnalytic.lean#L855). Descriptions are in the pack.

**A3:** For a graph G with combinatorial Laplacian L = D - A, the multiplicity of 0 as an eigenvalue of L equals the number of connected components of G.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`card_le_finrank`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ResidualSelmerDeterminantOrderBound.lean#L134), [`finrank_ker_mulVecLin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/IndefiniteReal/FinitePlaces/ExistsSmulOfMapResidueEqZero.lean#L130), [`finrank_ker_toLin'_add_rank_eq_card`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsLabel.lean#L721), [`finrank_leftKer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CompactnessStatement.lean#L259). Descriptions are in the pack.

**A4:** For a connected graph G on n vertices with Laplacian eigenvalues 0 = mu_1 < mu_2 <= ... <= mu_n, the number of spanning trees of G equals (1/n) * (mu_2 * mu_3 * ... * mu_n).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`det_aeval_prod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CharacterTheory/RootsCharpolyPowEqMapPow.lean#L31), [`det_one_sub_eq_sum_minors`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/TraceGap/DetOneSubEqSumMinors.lean#L18), [`eigenvalues_ne_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/FiniteCovolume/MainOf.lean#L61). Descriptions are in the pack.

**A5:** For any graph G with Laplacian L and any nonzero vector x in R^n, x^T L x = sum_{(u,v) in E} (x_u - x_v)^2, and the second smallest eigenvalue mu_2 equals the minimum of (x^T L x) / (x^T x) over all nonzero vectors x orthogonal to the all-ones vector.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement joins two separate facts: the quadratic-form identity and the Courant–Fischer characterization of mu_2. It also says "any graph" but uses the unweighted form of the sum, which fails for weighted graphs, a case Spielman treats throughout, unless the weights w_{uv} are included. A precise statement, proposed by a model: Let G = (V, E) be an undirected graph on n vertices with nonnegative edge weights w_{uv} (w = 1 for unweighted graphs) and Laplacian L = D − A. Then for every x in R^n, x^T L x = sum_{(u,v) in E} w_{uv} (x_u − x_v)^2, so L is positive semidefinite with L1 = 0. (Separate fact, from Courant–Fischer:) its second smallest eigenvalue is mu_2 = min over nonzero x with x ⟂ 1 of x^T L x / x^T x. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`quad_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/SiegelGramMemConeIntegerSquares.lean#L165), [`re_quad_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HeightKernels/PHermFormCompare.lean#L28). Descriptions are in the pack.

**A6:** If H is an induced subgraph of a graph G on n vertices obtained by deleting one vertex, and the adjacency eigenvalues of G and H are lambda_1 >= ... >= lambda_n and nu_1 >= ... >= nu_{n-1} respectively, then lambda_1 >= nu_1 >= lambda_2 >= ... >= nu_{n-1} >= lambda_n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`antitone_of_interlace`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GrowthBounds/BinomialRatio/StWeyl.lean#L31), [`origin_interlace`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/QuotientMetricDivisors/FinalW.lean#L233). Descriptions are in the pack.

**A7:** For a d-regular graph G on n vertices with smallest adjacency eigenvalue lambda_n < 0, the independence number alpha(G) satisfies alpha(G) <= n * (-lambda_n) / (d - lambda_n).

Answer: no match found.

### Random walks and mixing

**B1:** For a connected, non-bipartite finite graph G, the simple random walk with transition matrix P = D^{-1} A has a unique stationary distribution pi given by pi(v) = deg(v) / (2 * |E|), and the distribution at time t converges to pi as t tends to infinity.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`pow_of_apply_eq_sum_paths`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HeightProofs/CommuteGelfandInvariantMatrixUnitsOfGlRel.lean#L72). Descriptions are in the pack.

**B2:** For the lazy walk on a connected d-regular graph, ||P^t(u,.)-pi||_TV <= (1/2) sqrt(n) lambda_2^t, where lambda_2 is the second largest eigenvalue.

Answer: no match found.

**B3:** For any two vertices u and v in a connected graph G with m edges, the commute time C(u, v) of a simple random walk equals 2 * m * R_eff(u, v), where R_eff(u, v) is the effective resistance between u and v when each edge has unit resistance.

Answer: no match found.

**B4:** For any connected graph G with n vertices and m edges, the cover time of a simple random walk starting from any vertex is at most 2 * m * (n - 1).

Answer: no match found.

**B5:** t_cov <= t_hit * H_n, where H_n is the n-th harmonic number (Matthews bound, up to the indexing convention).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what t_cov, t_hit and n are: no chain, no irreducibility or finiteness hypothesis, and no definition of the two times. This matters because the bound needs t_hit to be the maximal expected hitting time max_{x,y} E_x(τ_y), not an average one. The phrase 'up to the indexing convention' is also vague. A precise statement, proposed by a model: Let (X_t) be an irreducible Markov chain on a finite state space Ω with |Ω| = n. Let t_hit = max_{x,y∈Ω} E_x(τ_y) and t_cov = max_{x∈Ω} E_x(τ_cov), where τ_cov is the first time every state has been visited. Then t_cov ≤ t_hit(1 + 1/2 + ... + 1/n) = t_hit·H_n, and in fact the bound holds with H_{n-1}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`harmonic_gap_sum_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L69), [`harmonic_pred_le_one_add_log`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LogNormCoeffSubLeBlockSphereLogMean.lean#L20), [`label_harm_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PieriBlockIdeals/PieriColumnMinors/UnitNormBounds.lean#L117), [`sum_range_inv_succ_le_one_add_log`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/AdmissibleSchurLemma.lean#L293). Descriptions are in the pack.

**B6:** A Markov chain on a finite state space with transition matrix P and distribution pi satisfies pi(x) P(x, y) = pi(y) P(y, x) for all x, y if and only if D_pi^{1/2} P D_pi^{-1/2} is a symmetric matrix, which implies all eigenvalues of P are real.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. D_pi^{-1/2} exists only if pi(x) > 0 for every x, and the statement never assumes this. With that assumption the equivalence and the real-eigenvalue conclusion are correct. Without it the symmetric matrix is undefined, and detailed balance can hold while P has non-real eigenvalues: take pi concentrated on an absorbing state, with a 3-cycle among the other states that leaks into it. A precise statement, proposed by a model: Let P be a transition matrix on a finite state space and pi a probability distribution with pi(x) > 0 for all x. Then pi(x)P(x,y) = pi(y)P(y,x) for all x, y if and only if D_pi^{1/2} P D_pi^{-1/2} is symmetric. In that case P is similar to a real symmetric matrix, so all eigenvalues of P are real. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (6): [`dc_symm_eig_real`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/TensorRepresentations/DecompA.lean#L145), [`diag_real_conj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/SiegelWeilProof/HolomorphicContinuation/AbsoluteConvergence/CayleyInverseConjTransposeMulApply.lean#L220), [`eq_eigenvectors_mul_diagonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HeightKernels/AssemblyAnalytic.lean#L855), [`exists_diag`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/NormPosOfIsUnit.lean#L85) and 2 more. Descriptions are in the pack.

### Expanders

**C1:** For the normalized Laplacian, nu_2/2 <= h(G) <= sqrt(2 nu_2), with h the conductance (Cheeger inequality).

Answer: no match found.

**C2:** |e(S,T) - d|S||T|/n| <= lambda sqrt(|S||T|(1-|S|/n)(1-|T|/n)) <= lambda sqrt(|S||T|), with e(S,T) counting ordered pairs (s,t), s in S, t in T, adjacent.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the expander mixing lemma, and the inequality itself is true, but G, n, d and lambda are never defined. The statement also never says that G is d-regular or that lambda is the largest absolute value of a nontrivial adjacency eigenvalue; the bound depends on both. A precise statement, proposed by a model: Let G be a d-regular graph on n vertices with adjacency eigenvalues d = λ1 ≥ λ2 ≥ ... ≥ λn, and let λ = max(|λ2|, |λn|). Then for all vertex subsets S, T ⊆ V, |e(S,T) − d|S||T|/n| ≤ λ sqrt(|S||T|(1−|S|/n)(1−|T|/n)) ≤ λ sqrt(|S||T|), where e(S,T) is the number of ordered pairs (s,t) with s ∈ S, t ∈ T and st an edge. Not yet confirmed by a person of the field.

**C3:** Alon-Boppana: for fixed d, any d-regular graph on n vertices has lambda_2 >= 2 sqrt(d-1) - o_n(1).

Answer: no match found.

**C4:** For primes p, q congruent to 1 mod 4 (distinct, q a quadratic residue condition), LPS Ramanujan graphs are (p+1)-regular with nontrivial |lambda| <= 2 sqrt(p).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The phrase "q a quadratic residue condition" never says which condition is meant or what it controls. That condition (the Legendre symbol (p/q)) decides whether the graph is non-bipartite on PSL(2,q) or bipartite on PGL(2,q), and so whether -(p+1) counts as a trivial eigenvalue. The construction itself, a Cayley graph with p+1 generators coming from the quaternion solutions of a^2+b^2+c^2+d^2=p, is also not specified. A precise statement, proposed by a model: Let p and q be distinct primes with p ≡ q ≡ 1 (mod 4). The LPS graph X^{p,q} is the Cayley graph built from the p+1 normalized integer solutions of a^2+b^2+c^2+d^2=p, and it is (p+1)-regular. If (p/q)=1 it is a non-bipartite graph on PSL(2,F_q) with q(q^2-1)/2 vertices; if (p/q)=-1 it is a bipartite graph on PGL(2,F_q) with q(q^2-1) vertices. In both cases every eigenvalue λ ≠ ±(p+1) satisfies |λ| ≤ 2√p, so the graph is Ramanujan. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`quadEx_prime`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/WeakShimuraTheory/FrobeniusFields/QuadEx.lean#L37). Descriptions are in the pack.

**C5:** For any fixed d >= 3 and epsilon > 0, a uniformly random d-regular graph on n vertices has all nontrivial adjacency eigenvalues bounded in absolute value by 2 * sqrt(d - 1) + epsilon with probability tending to 1 as n tends to infinity.

Answer: no match found.

**C6:** |N(S)| >= d^2 |S| / (lambda^2 + (d^2 - lambda^2) alpha) with lambda = max(|lambda_2|,|lambda_n|).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines its symbols. It does not say that G is a d-regular graph on n vertices, that λ_i are its adjacency eigenvalues, that S is an arbitrary vertex subset, that α = |S|/n, or that N(S) is the neighbourhood of S. With the intended reading it is Tanner's theorem and is true. A precise statement, proposed by a model: Let G be a d-regular graph on n vertices with adjacency eigenvalues d = λ_1 ≥ λ_2 ≥ … ≥ λ_n, and let λ = max(|λ_2|, |λ_n|). Then every vertex set S with |S| = αn satisfies |N(S)| ≥ d^2|S| / (λ^2 + (d^2 − λ^2)α), where N(S) is the set of vertices adjacent to some vertex of S (Tanner). Not yet confirmed by a person of the field.

### Flows and cuts

**D1:** In any directed or undirected capacitated network with source s and sink t, the maximum value of an s-t flow equals the minimum capacity of an s-t cut.

Answer: no match found.

**D2:** In any finite graph G and any two non-adjacent vertices s and t, the minimum number of vertices whose removal disconnects s from t equals the maximum number of pairwise internally vertex-disjoint s-t paths.

Answer: no match found.

**D3:** For any undirected graph G with non-negative edge capacities, there exists a weighted tree T on the same vertex set such that for every pair of vertices u and v, the minimum u-v cut capacity in G equals the minimum edge weight on the unique u-v path in T.

Answer: no match found.

**D4:** For any undirected graph G on n vertices with edge capacities, the ratio of the sparsest cut to the maximum concurrent multicommodity flow with all-pairs unit demands is at most O(log n).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`harmonic_gap_sum_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L69). Descriptions are in the pack.

**D5:** A multigraph G contains k edge-disjoint spanning trees if and only if for every partition P of the vertex set V(G) into r parts, the number of edges crossing P is at least k * (r - 1).

Answer: no match found.

**D6:** In a connected graph G with positive edge resistances r_e, among all unit flows from source s to sink t, the unique electrical flow induced by harmonic potentials minimizes the total energy sum_e r_e * f(e)^2.

Answer: no match found.

### Cheeger for graphs

**R1:** Discrete Cheeger inequality for regular graphs: (d-lambda_2)/2 <= h(G) <= sqrt(2 d (d-lambda_2)).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbols d, lambda_2 and h(G) are never defined. The inequality holds only for one reading: d the degree of a finite d-regular graph, lambda_2 the second-largest adjacency eigenvalue, and h(G) the unnormalized edge expansion. Under the normalized conductance or the normalized Laplacian, both common in network science, the stated bounds are wrong. A precise statement, proposed by a model: Let G be a finite d-regular graph on n vertices, and let lambda_2 be the second-largest eigenvalue of its adjacency matrix. Let h(G) = min over vertex sets S with 0 < |S| <= n/2 of |E(S, V\\S)|/|S|, the edge expansion. Then (d - lambda_2)/2 <= h(G) <= sqrt(2d(d - lambda_2)). Not yet confirmed by a person of the field.

### Mixing time

**R2:** Relaxation time bounds mixing: t_mix(eps) <= (1/gap) log(1/(eps pi_min)) for reversible chains.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. In Levin–Peres–Wilmer, 'gap' is the spectral gap 1−λ₂. The bound needs the absolute spectral gap γ* = 1 − max{|λ| : λ ≠ 1}, or else an assumption of laziness or aperiodicity, plus irreducibility. As written, the statement fails for periodic chains. A precise statement, proposed by a model: Let P be a reversible, irreducible transition matrix on a finite state space with stationary distribution π. Let γ* = 1 − max{|λ| : λ an eigenvalue of P, λ ≠ 1} be the absolute spectral gap and t_rel = 1/γ*. Then t_mix(ε) ≤ t_rel · log(1/(ε π_min)), where π_min = min_x π(x); for a lazy chain γ* equals the spectral gap 1 − λ₂. Not yet confirmed by a person of the field.

### Matrix-tree theorem

**R3:** Number of spanning trees equals any cofactor of the Laplacian.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the Matrix-Tree theorem with its objects left undefined. It does not say which graph's spanning trees are counted or which Laplacian is meant. The claim holds for the combinatorial Laplacian L = D − A of a finite graph, but not for the normalized Laplacian, which is also standard in network science. A precise statement, proposed by a model: Let G be a finite (multi)graph without loops, with combinatorial Laplacian L = D − A, where D is the diagonal degree matrix and A the adjacency matrix. Then every cofactor (−1)^{i+j} det L(i|j) of L equals the number of spanning trees of G. In particular, this holds when the cofactor is the determinant of L with any one row and the corresponding column deleted. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (7): [`core_row`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJDHatJDRInvEig.lean#L33), [`det_corner`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/SupportLoc.lean#L225), [`det_eq_det_submatrix_succ`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/ResolutionOfSingularities/EmbeddedResolution/EtaleCoordinates/StrictNormalCrossingsHypersurfaceRestriction.lean#L642), [`det_sub_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/CovariantHatDecomposition/SkipOneEqSuccAbove.lean#L128) and 3 more. Descriptions are in the pack.

### Interlacing and hoffman

**R4:** Hoffman bound: chromatic number >= 1 - lambda_1/lambda_n.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says that lambda_1 and lambda_n are the largest and smallest eigenvalues of the adjacency matrix, or which graphs it applies to. It also omits the requirement that the graph have at least one edge: for an edgeless graph lambda_n = 0, so the right-hand side is undefined. A precise statement, proposed by a model: Let G be a finite simple graph with at least one edge, and let lambda_1 >= ... >= lambda_n be the eigenvalues of its adjacency matrix. Then the chromatic number satisfies chi(G) >= 1 - lambda_1/lambda_n (here lambda_n < 0). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`sum_eig`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/NormPosOfIsUnit.lean#L64). Descriptions are in the pack.

### Sparsifiers

**R5:** Every graph has a (1±eps) spectral sparsifier with O(n/eps^2) edges.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`smul_inv_mul_posSemidef_uniform_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/InvHodgeMetricGramMumfordGoodGrowthBoundaryChart.lean#L381). Descriptions are in the pack.
