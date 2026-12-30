# What the proof holds for computational complexity and pseudorandomness

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 1. For 7 it holds only general lemmas, and for 22 no match was found. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 1 | 2 |
| only a lemma that a proof of it could use | 7 | 15 |
| no match found | 22 | 13 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Structural complexity | 4 | 0 | 0 | 0 | 4 |
| Circuit complexity | 5 | 0 | 0 | 1 | 4 |
| Communication complexity | 3 | 0 | 0 | 1 | 2 |
| Derandomisation and pseudorandomness | 4 | 0 | 0 | 1 | 3 |
| Expanders and extractors | 4 | 0 | 0 | 1 | 3 |
| Probabilistically checkable proofs | 2 | 0 | 0 | 1 | 1 |
| Polynomial methods | 3 | 0 | 1 | 0 | 2 |
| Switching lemma consequence | 1 | 0 | 0 | 0 | 1 |
| Impagliazzo–wigderson hardness | 1 | 0 | 0 | 0 | 1 |
| Expander mixing lemma | 1 | 0 | 0 | 1 | 0 |
| Schwartz–zippel / reed-muller | 1 | 0 | 0 | 1 | 0 |
| Karchmer–wigderson games | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/complexity.needs.json` and `packs/complexity.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+complexity%3A+); the form asks for the same three things.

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

One of the two models named 15 more; they are in `packs/complexity.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| G1 | [`exists_eval_ne_zero_of_totalDegree_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/CMDeterminantIdeals/CMIdealValuations/LargeResidueExtensionLemma.lean#L30) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `MvPolynomial.combinatorial_nullstellensatz_exists_eval_ne_zero` (a proof compiled) | yes |

## Every fact on the list

### Structural complexity

**A1:** The Boolean satisfiability problem SAT is NP-complete under polynomial-time many-one reductions.

Answer: no match found.

**A2:** For time-constructible f, DTIME(f(n)) is strictly contained in DTIME(f(n) log f(n)) for multitape TMs, per Hennie–Stearns; more precisely, DTIME(o(f(n)/log f(n))) is strictly contained in DTIME(f(n)).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The first claim, DTIME(f) ⊊ DTIME(f log f), does not follow from the Hennie–Stearns hierarchy and is stronger than what that theorem gives. The theorem needs f(n) log f(n) = o(g(n)) to separate DTIME(f) from DTIME(g), so it says nothing when g is exactly f log f. The second clause is the actual theorem, so calling it a 'more precise' form of the first is wrong; the statement merges an unjustified claim with the real result. A precise statement, proposed by a model: (Hennie–Stearns time hierarchy) For multitape Turing machines and time-constructible functions f, g with f(n) ≥ n and f(n) log f(n) = o(g(n)), DTIME(f(n)) ⊊ DTIME(g(n)). Equivalently, for time-constructible f, DTIME(o(f(n)/log f(n))) ⊊ DTIME(f(n)). Not yet confirmed by a person of the field.

**A3:** For any space-constructible function s(n) >= log n, NSPACE(s(n)) is contained in DSPACE(s(n)^2).

Answer: no match found.

**A4:** Toda's theorem: PH is contained in P^#P.

Answer: no match found.

### Circuit complexity

**B1:** Huang's theorem: s(f) >= sqrt(deg(f)).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what f ranges over and never defines s(f) or deg(f). The inequality holds only for Boolean functions, with s the sensitivity and deg the degree of the unique multilinear polynomial over the reals representing f. Without the quantifier and these definitions the statement cannot be checked. A precise statement, proposed by a model: For every Boolean function f: {0,1}^n → {0,1}, s(f) ≥ sqrt(deg(f)). Here s(f) is the maximum over inputs x of the number of coordinates i such that flipping x_i changes f(x), and deg(f) is the degree of the unique multilinear real polynomial agreeing with f on {0,1}^n. Not yet confirmed by a person of the field.

**B2:** For sufficiently large n, almost all Boolean functions on n variables require Boolean circuits of size at least 2^n / (2n).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`eventually_lt_two_pow`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/PrimePowDvdTiltUniformizerPowAcrisEventually.lean#L54). Descriptions are in the pack.

**B3:** For any k-DNF formula F and a random restriction rho that leaves each variable unset independently with probability p, the probability that F|_rho cannot be computed by a decision tree of depth s is at most (5pk)^s.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say how the variables that do get fixed are assigned. The switching lemma needs them set independently and uniformly to 0/1. A fixed or biased assignment breaks it: with every fixed variable set to 1, the 1-DNF OR_i ¬x_i becomes an OR of about pn free variables, whose decision-tree depth is large with probability near 1, far above (5p)^s. A precise statement, proposed by a model: Let F be a DNF in which every term has at most k literals. Let ρ be a p-random restriction: independently for each variable, leave it unset with probability p, and otherwise set it to 0 or 1 with probability (1-p)/2 each. Then for every s ≥ 0, Pr[F|_ρ has no decision tree of depth < s] ≤ (5pk)^s, which in particular bounds the probability that F|_ρ needs depth greater than s. Not yet confirmed by a person of the field.

**B4:** For distinct primes p and q, MOD_q requires exponential-size constant-depth circuits with AND, OR, NOT and MOD_p gates (Razborov–Smolensky).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. "Exponential-size" is vague and overstated. The Razborov–Smolensky bound is 2^{Ω(n^{1/(2d)})} for depth d, which shrinks as d grows. A truly exponential 2^{Ω(n)} lower bound is false, since MOD_q has depth-d AC0 circuits of size 2^{O(n^{1/(d-1)})}. The statement also leaves implicit that gates have unbounded fan-in. A precise statement, proposed by a model: Let p and q be distinct primes (more generally, p prime and q not a power of p). Then for every constant d, any depth-d circuit with unbounded fan-in AND, OR, NOT and MOD_p gates computing MOD_q on n inputs has size 2^{Ω(n^{1/(2d)})}. Not yet confirmed by a person of the field.

**B5:** If NP is contained in P/poly, then the polynomial hierarchy collapses to its second level Sigma_2^P.

Answer: no match found.

### Communication complexity

**C1:** For any Boolean function f: X x Y -> {0,1}, the deterministic two-party communication complexity D(f) is at least log2(rank(M_f)), where M_f is the communication matrix of f over any field.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`le_rank_iff_exists_det_ne_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/WhittakerCells.lean#L28). Descriptions are in the pack.

**C2:** By Yao's minimax principle, R^pub_eps(f) = max over mu of D^mu_eps(f) (public-coin randomized complexity).

Answer: no match found.

**C3:** For public-coin protocols, R_eps(f) >= D^mu_eps(f) >= log2((1 - 2*eps)/disc_mu(f)).

Answer: no match found.

### Derandomisation and pseudorandomness

**D1:** If one-way functions exist, then pseudorandom generators exist.

Answer: no match found.

**D2:** If there exists a language in E = DTIME(2^O(n)) that requires Boolean circuits of size 2^Omega(n), then BPP = P.

Answer: no match found.

**D3:** Valiant–Vazirani: there is a randomized polynomial-time reduction from SAT to USAT, mapping unsatisfiable formulas to unsatisfiable ones and satisfiable ones to uniquely satisfiable with probability at least 1/poly(n).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`existsUnique_of_range`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UniformizationProofs/ExistsExpansionSectionLineBundlePower.lean#L557). Descriptions are in the pack.

**D4:** If H is a family of pairwise independent hash functions from {0,1}^n to {0,1}^m and X is a random variable on {0,1}^n with min-entropy at least k, then for h chosen uniformly from H, the distribution (h, h(X)) is eps-close in statistical distance to the uniform distribution whenever m <= k - 2*log2(1/eps).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says that h is chosen independently of X. The lemma fails without this: if h is uniform but correlated with X, h(X) need not be close to uniform given h. The target distribution, uniform on H × {0,1}^m, is also left implicit. A precise statement, proposed by a model: Let H be a pairwise independent (or merely universal) family of hash functions from {0,1}^n to {0,1}^m, and let X be a random variable on {0,1}^n with min-entropy at least k. Let h be uniform on H and independent of X. If m <= k - 2*log2(1/eps), then (h, h(X)) is eps-close in statistical distance to (h, U_m), the uniform distribution on H × {0,1}^m; in fact the distance is at most eps/2. Not yet confirmed by a person of the field.

### Expanders and extractors

**E1:** For any d-regular graph G on n vertices with second largest eigenvalue in absolute value lambda, and any vertex subsets S and T, the number of edges e(S, T) between S and T satisfies |e(S, T) - d*|S|*|T|/n| <= lambda * sqrt(|S|*|T|).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bound holds only if e(S, T) counts ordered pairs (s, t) with s in S, t in T and st an edge, so that edges inside S∩T count twice; the statement never defines e(S, T) this way. Read literally as the number of edges with one endpoint in S and one in T, it fails: for K_n with n ≥ 4 and S = T = V, the difference is n(n-1)/2, which exceeds λ·n = n. A precise statement, proposed by a model: Let G be a d-regular graph on n vertices with adjacency eigenvalues d = λ_1 ≥ λ_2 ≥ ... ≥ λ_n, and let λ = max(|λ_2|, |λ_n|). For any S, T ⊆ V, let e(S, T) be the number of ordered pairs (s, t) with s ∈ S, t ∈ T and st an edge. Then |e(S, T) − d|S||T|/n| ≤ λ·sqrt(|S||T|). Not yet confirmed by a person of the field.

**E2:** Cheeger–Alon–Milman: (d - lambda_2)/2 <= h(G) <= sqrt(2*d*(d - lambda_2)).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The inequality is the standard discrete Cheeger inequality, but nothing is defined. The statement never says that G is a finite connected d-regular graph, that lambda_2 is the second-largest eigenvalue of its adjacency matrix, or which expansion h(G) means. Under other readings, such as vertex expansion, a normalized Laplacian eigenvalue, or a non-regular graph, the constants are wrong or d has no meaning. A precise statement, proposed by a model: Let G be a finite d-regular graph on n vertices, with adjacency eigenvalues d = lambda_1 >= lambda_2 >= ... >= lambda_n. Let h(G) = min over vertex sets S with 0 < |S| <= n/2 of |E(S, V\\S)|/|S| (edge expansion). Then (d - lambda_2)/2 <= h(G) <= sqrt(2 d (d - lambda_2)). Not yet confirmed by a person of the field.

**E3:** For any d-regular graph on n vertices, the second largest eigenvalue lambda_2 satisfies lambda_2 >= 2*sqrt(d - 1) - o_n(1) as n tends to infinity.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says that d is a fixed constant independent of n, and the o_n(1) term depends on d. If d may grow with n the bound fails: the complete graph K_n is (n-1)-regular with lambda_2 = -1, far below 2*sqrt(n-2). A precise statement, proposed by a model: (Alon–Boppana, Nilli's proof.) Fix an integer d >= 2. For every d-regular graph G on n vertices, the second largest adjacency eigenvalue satisfies lambda_2(G) >= 2*sqrt(d-1) - o(1), where the o(1) term depends only on d and tends to 0 as n -> infinity. More precisely, if G has diameter at least 2k+2, then lambda_2(G) >= 2*sqrt(d-1) - (2*sqrt(d-1) - 1)/(k+1). Not yet confirmed by a person of the field.

**E4:** The probability that a t-step walk with stationary start stays in S with |S|=mu*n is at most (mu + lambda/d)^t... precisely, at most sqrt(mu)*(mu + (1-mu)*lambda/d)^t.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says the walk is on a connected d-regular graph on n vertices, and never defines lambda (it should be the largest absolute value of a nontrivial adjacency eigenvalue). It also states two different bounds joined by an ellipsis and 'precisely', leaving unclear which bound is claimed and whether a t-step walk visits t or t+1 vertices. A precise statement, proposed by a model: Let G be a d-regular graph on n vertices whose nontrivial adjacency eigenvalues all have absolute value at most lambda, and let S be a set of mu*n vertices. A random walk v_0, v_1, ..., v_t, with v_0 uniform and each step to a uniformly random neighbour, satisfies Pr[v_0, ..., v_t all lie in S] <= mu*(mu + (1-mu)*lambda/d)^t <= (mu + lambda/d)^t. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`sum_le_sqrt_card_mul_sqrt_sum_sq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/ThetaMetrics/SumFinsuppAntidiagProdPowDivMultiFactorial.lean#L135). Descriptions are in the pack.

### Probabilistically checkable proofs

**F1:** NP equals PCP(O(log n), O(1)), the class of languages with probabilistically checkable proofs using O(log n) random bits and O(1) query bits.

Answer: no match found.

**F2:** Raz's parallel repetition theorem: if val(G) <= 1 - eps with answer size s, then val(G^k) <= (1 - eps^c)^(k/log s) for a universal constant c.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say what G is: a two-prover one-round game, with G^k its k-fold parallel repetition. It also drops the implicit constant in the exponent: Raz's bound is (1-ε^c)^{Ω(k/log s)}, not exactly (1-ε^c)^{k/log s}. It also needs s ≥ 2 so that log s > 0. A precise statement, proposed by a model: There are universal constants c, c' > 0 such that the following holds. If G is a two-prover one-round game with answer alphabet of size s ≥ 2 and val(G) ≤ 1 - ε, where 0 < ε ≤ 1, then the k-fold parallel repetition satisfies val(G^k) ≤ (1 - ε^c)^{c' k / log s}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`log_add_rpow_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/StandardLatticesDiagonal.lean#L19). Descriptions are in the pack.

### Polynomial methods

**G1:** For any nonzero polynomial P(x_1, ..., x_n) of total degree d over a field F and any finite subset S of F, if x_1, ..., x_n are chosen uniformly and independently from S, then Pr[P(x_1, ..., x_n) = 0] <= d / |S|.

Answer: a special case.

- [`exists_eval_ne_zero_of_totalDegree_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/CMDeterminantIdeals/CMIdealValuations/LargeResidueExtensionLemma.lean#L30) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `MvPolynomial.combinatorial_nullstellensatz_exists_eval_ne_zero` (a proof compiled)): Let k be a field, σ a finite set indexing the variables, and p a nonzero polynomial over k in those variables. If S is a finite subset of k whose cardinality exceeds the total degree of p, then there is an assignment x from σ to k at which p is nonzero.
- Lemmas that a proof could use (1): [`card_le_natDegree_of_eval_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/LocDensFFIn.lean#L57). Descriptions are in the pack.

**G2:** Q(f) >= deg~(f)/2, where deg~ is the approximate degree (Beals et al.).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The inequality is the right one, but the statement never defines Q(f) or the function class. The constant 1/2 is only valid when the error bound of the quantum algorithm equals the error parameter of the approximate degree, and neither is stated. If Q allows error close to 1/2 while deg~ uses error 1/3, the inequality as written can fail. A precise statement, proposed by a model: For every Boolean function f:{0,1}^n→{0,1}, let Q_ε(f) be the minimum number of queries made by a quantum algorithm computing f with error at most ε on every input. Let deg~_ε(f) be the minimum degree of a real polynomial p with |p(x)−f(x)| ≤ ε for all x. Then Q_ε(f) ≥ deg~_ε(f)/2, and in particular Q_2(f) ≥ deg~(f)/2 with ε = 1/3 (Beals et al.). Not yet confirmed by a person of the field.

**G3:** For any symmetric Boolean function f on n variables, its approximate degree is Theta(sqrt(n * Gamma(f))), where Gamma(f) = min{|2k - n + 1| : f(k) != f(k+1)}.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The formula is wrong. Paturi's theorem gives Theta(sqrt(n(n - Gamma(f)))), not Theta(sqrt(n * Gamma(f))). Gamma(f) is close to n when the switch point is near the ends, and close to 0 when it is near the middle, so the stated formula inverts the behaviour. A precise statement, proposed by a model: For every non-constant symmetric Boolean function f on n variables, with f(x) depending only on the Hamming weight |x| and written f_k for weight k, let Gamma(f) = min{|2k - n + 1| : 0 <= k <= n-1, f_k != f_{k+1}}. Then the approximate degree of f (minimum degree of a real polynomial p with |p(x) - f(x)| <= 1/3 for all x in {0,1}^n) is Theta(sqrt(n(n - Gamma(f)))). Not yet confirmed by a person of the field.

### Switching lemma consequence

**R1:** Parity requires depth-d AC0 circuits of size 2^{Omega(n^{1/(d-1)})}.

Answer: no match found.

### Impagliazzo–wigderson hardness

**R2:** Nisan–Wigderson generators from average-case hard functions yield derandomisation of BPP.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It omits that the hard function must be computable in exponential time (E), and it does not say what hardness is needed, against which circuits, or what derandomisation results. The conclusion depends on the hardness level: exponential average-case hardness gives BPP = P, while weaker hardness gives only subexponential-time simulations. A precise statement, proposed by a model: If there is a Boolean function f in E = DTIME(2^{O(n)}) and a constant ε > 0 such that every circuit of size 2^{εn} computes f correctly on at most a 1/2 + 2^{-εn} fraction of inputs of length n, then the Nisan–Wigderson generator built from f has seed length O(log m) and fools circuits of size m, so BPP = P. More generally, if f in E is (1/2 + 1/s)-hard for circuits of size s(n), then BPP ⊆ DTIME(2^{O(ℓ(n))}) for a seed length ℓ that grows as s grows. Not yet confirmed by a person of the field.

### Expander mixing lemma

**R3:** Random walks on expanders mix: the distribution's L2 distance to uniform shrinks by a factor lambda/d per step.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbols d and lambda are never defined, and neither is 'expander'. The bound holds only for a d-regular graph with lambda = max(|λ2|, |λn|), the largest absolute nontrivial eigenvalue; if lambda means λ2 alone, it fails for bipartite graphs. Also, 'shrinks by a factor lambda/d' should be an upper bound ('at most'), not an exact rate. A precise statement, proposed by a model: Let G be a connected d-regular graph on n vertices with adjacency eigenvalues d = λ1 ≥ λ2 ≥ … ≥ λn, and let λ = max(|λ2|, |λn|). Let A be the adjacency matrix and Â = A/d the random-walk matrix. Then for every probability distribution p on V, ||Âp − u||_2 ≤ (λ/d)·||p − u||_2, where u is the uniform distribution; hence after t steps ||Â^t p − u||_2 ≤ (λ/d)^t. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`norm_pow_le_of_eigenvalues_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/MatrixCoefficientHeckeDecay.lean#L23), [`pb_trace_pow_herm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/FormalDegree/PolarBasicA.lean#L28). Descriptions are in the pack.

### Schwartz–zippel / reed-muller

**R4:** Distinct degree-d polynomials agree on at most a d/|F| fraction of points, giving Reed–Muller code distance.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the Schwartz–Zippel bound, but the statement leaves out what it needs. It does not say the field F is finite, that the polynomials are in m variables evaluated on all of F^m, or that 'degree d' means total degree at most d. Under individual degree d the bound fails: over F_3 the polynomials xy and 0 have individual degree 1 but agree on 5/9 > 1/3 of F_3^2. A precise statement, proposed by a model: Let F be a finite field and let p ≠ q be polynomials in F[x_1,…,x_m] of total degree at most d. Then Pr_{a∈F^m}[p(a)=q(a)] ≤ d/|F| (Schwartz–Zippel). Hence, for d < |F|, the Reed–Muller code of evaluations on F^m of polynomials of total degree at most d has relative distance at least 1 − d/|F|. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`card_le_natDegree_of_eval_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/LocDensFFIn.lean#L57), [`exists_eval_ne_zero_of_totalDegree_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/CMDeterminantIdeals/CMIdealValuations/LargeResidueExtensionLemma.lean#L30), [`finite_and_ncard_le_of_fibres_roots`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/CuspDiscreteDecompositionOfDecay.lean#L491). Descriptions are in the pack.

### Karchmer–wigderson games

**R5:** Circuit depth of f equals the communication complexity of its Karchmer–Wigderson game.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not fix the circuit model, and equality holds only for fan-in-2 AND/OR circuits with negations at the inputs (De Morgan basis); with unbounded fan-in or a full binary basis it fails or holds only up to constants. It also leaves the game and the kind of communication complexity undefined, and omits that f must be non-constant for the game to make sense. A precise statement, proposed by a model: For every non-constant Boolean function f:{0,1}^n→{0,1}, the minimum depth of a fan-in-2 circuit over {AND, OR} with negations only at the inputs (De Morgan basis) that computes f equals the deterministic communication complexity of the Karchmer–Wigderson relation R_f. In R_f, Alice holds x∈f^{-1}(1), Bob holds y∈f^{-1}(0), and they must output an index i with x_i≠y_i. Analogously, for monotone f, monotone depth equals the complexity of the monotone game, in which they must find i with x_i=1 and y_i=0. Not yet confirmed by a person of the field.
