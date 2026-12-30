# What the proof holds for statistical mechanics

**In short:** The proof holds no theorem that states a fact of this list in full or as a special case, when both judging models have to agree. For 11 of the 30 facts it holds general lemmas that a proof of the fact could use, and for 19 no match was found. Candidates that only one of the two models accepted are left off this page, because a single model is wrong too often; they are in the pack, marked. On its route, the proof relies on 0 published results that the field uses itself and 1 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 0 | 1 |
| only a lemma that a proof of it could use | 11 | 20 |
| no match found | 19 | 9 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Partition functions and thermodynamics | 5 | 0 | 0 | 1 | 4 |
| Lattice models and correlations | 5 | 0 | 0 | 0 | 5 |
| Transfer matrices and exact solutions | 5 | 0 | 0 | 4 | 1 |
| Large deviations and ensembles | 5 | 0 | 0 | 2 | 3 |
| Phase transitions and gibbs measures | 5 | 0 | 0 | 2 | 3 |
| Gibbs variational principle | 1 | 0 | 0 | 0 | 1 |
| Cluster expansion | 1 | 0 | 0 | 1 | 0 |
| Random cluster representation | 1 | 0 | 0 | 0 | 1 |
| Griffiths inequalities | 1 | 0 | 0 | 0 | 1 |
| Sanov cramér equivalence | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/statistical-mechanics.needs.json` and `packs/statistical-mechanics.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+statistical-mechanics%3A+); the form asks for the same three things.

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

- **Derived from hypotheses, not proved outright:** [Weyl integration formula over a compact real form group](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/WeylIntegrationSum.lean#L18). Group integrals of Weyl type arise in partition functions and averages over compact symmetry groups in matrix models. In the proof: a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement; its statement needs 14 definitions of the proof.

One of the two models named 13 more; they are in `packs/statistical-mechanics.route.jsonl`.

## Facts with a full statement or a special case

None.

## Every fact on the list

### Partition functions and thermodynamics

**A1:** For a lattice gas or spin system with a translation-invariant, absolutely summable interaction, the finite-volume pressure (or free energy per site) converges along van Hove sequences of finite boxes to a finite limit independent of the sequence and boundary conditions.

Answer: no match found.

**A2:** The infinite-volume pressure as a function of the chemical potential or external field is convex, and hence continuous and differentiable almost everywhere.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement assumes the infinite-volume pressure exists and is finite without giving any hypotheses on the system. Ruelle's theorem needs stability and temperedness or regularity conditions on the interaction, and a van Hove limit, for the thermodynamic limit to exist and be finite. Continuity also holds only on the open interval where the pressure is finite. A precise statement, proposed by a model: For a lattice or continuous system with a stable, tempered interaction (e.g. an absolutely summable lattice potential), the pressure p(μ) = lim_{Λ↑∞} |Λ|^{-1} log Ξ_Λ(μ) exists along van Hove sequences and is finite for real μ (or field h). It is a convex function, hence continuous and differentiable at all but countably many points. Not yet confirmed by a person of the field.

**A3:** For a ferromagnetic Ising model with nonnegative pair couplings and uniform complex field, with z = exp(-2 beta h), all zeros of the partition function in z lie on the unit circle |z| = 1 (Lee-Yang theorem).

Answer: no match found.

**A4:** For a ferromagnetic Ising model on a finite graph with nonnegative couplings and nonnegative external fields, the expectation of any product of spins is nonnegative, and the correlation between any two products of spins is nonnegative.

Answer: no match found.

**A5:** For any finite-state system, the free energy is the infimum over all probability distributions of the expected energy minus temperature times Shannon entropy, achieved uniquely by the Gibbs distribution.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines the free energy (it must be F = -T log Z with Z = Σ_x e^{-H(x)/T}) or the Gibbs distribution, and it does not state the requirement T > 0 under which the minimizer exists and is unique. At T = 0 with a degenerate ground state the minimizer is not unique. For T < 0, which finite spin systems allow, the minimizer is a point mass, not the Gibbs distribution. A precise statement, proposed by a model: Let Ω be a finite set, H: Ω → ℝ an energy function, and T > 0, with Boltzmann's constant set to 1. Then for every probability distribution p on Ω, Σ_x p(x)H(x) − T(−Σ_x p(x) log p(x)) ≥ −T log Σ_x e^{−H(x)/T}. Equality holds if and only if p is the Gibbs distribution p(x) = e^{−H(x)/T}/Σ_y e^{−H(y)/T}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`jensen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ArithHilbertSamuelSmallSectionsChangeOfMetric.lean#L461), [`jensen_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSemisimpleRepresentationTprodChevalley.lean#L1188), [`logSumExp_lower`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/CasimirCoefficients/DecALogLower.lean#L55), [`sel_exists`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThickFrames/topsGroup.lean#L986). Descriptions are in the pack.

### Lattice models and correlations

**B1:** If a strictly positive probability measure on a finite distributive lattice satisfies the FKG lattice condition mu(x join y) mu(x meet y) >= mu(x) mu(y), then any two increasing functions are positively correlated.

Answer: no match found.

**B2:** If two strictly positive probability measures mu_1 and mu_2 on a finite distributive lattice satisfy mu_1(x join y) mu_2(x meet y) >= mu_1(x) mu_2(y) for all x and y, then mu_1 stochastically dominates mu_2.

Answer: no match found.

**B3:** For a ferromagnetic Ising model with zero external field, the truncated four-point correlation function <s_i s_j s_k s_l> - <s_i s_j><s_k s_l> - <s_i s_k><s_j s_l> - <s_i s_l><s_j s_k> is less than or equal to zero.

Answer: no match found.

**B4:** For a ferromagnetic Ising model with zero field, if a finite set S separates x from y, then <s_x s_y> <= sum over z in S of <s_x s_z><s_z s_y> (Simon-Lieb inequality, with x in S or appropriate boundary convention).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The clause "with x in S or appropriate boundary convention" is vague and does not define the setting. If x is in S the inequality is trivial (the z = x term already equals <s_x s_y>), so the real condition is that x, y lie outside S. The statement also never says what "separates" means, namely relative to the bond graph of a pair (e.g. nearest-neighbour) ferromagnetic interaction; nor does it fix the volume or boundary conditions. A precise statement, proposed by a model: For a ferromagnetic Ising model with pair couplings J_{uv} >= 0 and zero field (in finite volume, or an infinite-volume limit such as the free or plus state), let x, y be sites not in S. Suppose the finite set S separates x from y, meaning every path of nonzero bonds from x to y meets S. Then <s_x s_y> <= sum_{z in S} <s_x s_z> <s_z s_y> (Simon); Lieb's sharpening replaces <s_x s_z> by the correlation in the region enclosed by S containing x. Not yet confirmed by a person of the field.

**B5:** For a reflection-positive ferromagnetic spin system with O(N) symmetry on Z^d, d >= 3, the infrared bound states that the Fourier transform of the two-point function satisfies <hat{S}(k)> <= C/(beta |k|^2) for small nonzero k (Fröhlich-Simon-Spencer).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bound is true in spirit, but the statement does not say what C depends on or how Ŝ(k) is defined (finite torus, k ≠ 0, or infinite-volume limit). The |k|^2 form is the nearest-neighbour case, where the sharp statement is Ŝ(k) ≤ N/(2βE(k)) with E(k) = Σ(1 − cos k_i); the restriction d ≥ 3 is not needed for the bound itself, only for deducing long-range order. A precise statement, proposed by a model: For the nearest-neighbour classical O(N) Heisenberg model (or any reflection-positive model with Gaussian domination) on the torus (Z/LZ)^d, for every nonzero k in the dual torus, Σ_x e^{ik·x}⟨S_0·S_x⟩ ≤ N/(2β Σ_{i=1}^d (1 − cos k_i)), uniformly in L. The constant is C = N/(2β) up to the |k|^2 approximation of E(k). In d ≥ 3 this bound implies spontaneous magnetization at large β. Not yet confirmed by a person of the field.

### Transfer matrices and exact solutions

**C1:** For a finite-state 1D spin system with finite-range interactions, the transfer matrix is positive (or primitive) so Perron-Frobenius gives a simple largest eigenvalue, and the free energy per site is minus (1/beta) times the log of this eigenvalue.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not require the interaction energies to be finite (no hard constraints) or β to be finite and positive. Without these, the transfer matrix need not be positive or primitive: a two-state chain that forbids equal neighbours has T = [[0,1],[1,0]] with eigenvalues ±1, so there is no dominant eigenvalue. It also leaves implicit that the free-energy formula holds only in the thermodynamic limit N→∞, and the hedge 'positive (or primitive)' does not say which applies when (for interaction range r>1 the block transfer matrix is primitive rather than positive). A precise statement, proposed by a model: For a 1D spin system with finitely many states per site, translation-invariant finite-range interactions with all energies finite, and 0<β<∞, the (block) transfer matrix has strictly positive entries, or for range r>1 with overlapping blocks is primitive. By Perron–Frobenius it therefore has a simple eigenvalue λ_max>0 strictly exceeding all others in modulus, and the free energy per site in the thermodynamic limit is f = −(1/β) ln λ_max. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exp_log_of_pos_spectrum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/RealPlaceAnalysis/RealPlaceTaylor/IndefiniteUnitaryPreservesForm.lean#L84). Descriptions are in the pack.

**C2:** For a 1D finite-state spin system with finite-range interactions and a primitive transfer matrix, correlations decay exponentially, with correlation length 1/log(lambda_1/|lambda_2|) for the second-largest modulus eigenvalue.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Exponential decay at the rate set by lambda_1 and |lambda_2| is only an upper bound for all local observables. It is attained only when the observable has nonzero matrix elements between the leading eigenvector and an eigenvector of modulus |lambda_2|; for other observables correlations decay faster (e.g. energy–energy truncated correlations in the zero-field Ising chain vanish). For range r > 1, distance is also measured in blocks of the transfer matrix, which the statement does not say. A precise statement, proposed by a model: For a 1D finite-state spin chain with finite-range interactions whose transfer matrix T (acting on blocks of r consecutive spins) is primitive, with Perron eigenvalue lambda_1 and next-largest modulus |lambda_2| < lambda_1, the truncated correlation of any local observables satisfies |<A_0 B_n> - <A><B>| <= C n^k (|lambda_2|/lambda_1)^n, with n counted in blocks and k one less than the largest Jordan block size for |lambda_2|. Hence the correlation length is xi = 1/ln(lambda_1/|lambda_2|), and this rate is attained for observables with nonzero overlap with a |lambda_2| eigenvector (otherwise decay is faster). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`decay_of_mem_span`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/UnitaryRepFormalDegreeBound.lean#L544). Descriptions are in the pack.

**C3:** For the 2D nearest-neighbor Ising model on the square lattice with zero field and couplings J_1, J_2, the free energy per site is given by Onsager's double integral formula, with a logarithmic specific-heat singularity at sinh(2 beta J_1) sinh(2 beta J_2) = 1.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement names "Onsager's double integral formula" without writing it, so the main claim cannot be checked. It also never says what J_1 and J_2 are (horizontal and vertical couplings) or what sign they take. With mixed signs, e.g. J_1>0 and J_2<0, the condition sinh(2βJ_1)sinh(2βJ_2)=1 can never hold, yet the model still has a logarithmic singularity at sinh(2βJ_1)sinh(2β|J_2|)=1. A precise statement, proposed by a model: For the zero-field square-lattice Ising model H = -J_1 Σ_{horiz} s_i s_j - J_2 Σ_{vert} s_i s_j, the free energy per site is -βf = ln 2 + (1/(8π²)) ∫_0^{2π}∫_0^{2π} ln[cosh(2βJ_1)cosh(2βJ_2) - sinh(2βJ_1)cos θ_1 - sinh(2βJ_2)cos θ_2] dθ_1 dθ_2. The specific heat has a logarithmic singularity exactly at sinh(2β|J_1|)sinh(2β|J_2|)=1, which for ferromagnetic J_1, J_2 > 0 reads sinh(2βJ_1)sinh(2βJ_2)=1. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`hasDerivAt_sinh_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/AsmMultMain.lean#L446), [`integrableOn_log_one_sub_sq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Intersections/PFibreLocal.lean#L807). Descriptions are in the pack.

**C4:** If the R-matrix satisfies the Yang-Baxter equation, together with suitable invertibility conditions, transfer matrices with different spectral parameters commute.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says how the transfer matrix is built from the R-matrix (which local weights, periodic boundary conditions, same horizontal row). "Suitable invertibility conditions" is too vague to check; the actual requirement is that the intertwining R-matrix is invertible at the relevant argument. A precise statement, proposed by a model: Let L_{a,j}(u) be local Lax operators and R_{ab}(u-v) an invertible matrix satisfying the RLL relation R_{ab}(u-v) L_{a,j}(u) L_{b,j}(v) = L_{b,j}(v) L_{a,j}(u) R_{ab}(u-v) for each site j; for the fundamental model L = R, this is the Yang-Baxter equation. Then the periodic row-to-row transfer matrices t(u) = tr_a L_{a,N}(u)···L_{a,1}(u) satisfy [t(u), t(v)] = 0 for all u, v. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`ybe_alg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/QEFirstMulSecondEqSwap.lean#L85). Descriptions are in the pack.

**C5:** For the two-dimensional nearest-neighbor Ising model on the square lattice at zero external field, the partition function at inverse temperature beta is related by an explicit factor to the partition function on the dual lattice at dual inverse temperature beta*, where sinh(2 beta J) sinh(2 beta* J) = 1.

Answer: no match found.

### Large deviations and ensembles

**D1:** For a sequence of i.i.d. real-valued random variables with finite moment generating function in a neighborhood of the origin, the empirical mean satisfies a large deviation principle with good rate function given by the Legendre-Fenchel transform of the cumulant generating function.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`cumulant_lower_bound_of_bounded_centred`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/ProdLeadMinorDecay.lean#L227), [`lse_convexOn`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/FormalDegree/FiPmatEqFiOneSmulPmat.lean#L45), [`lse_lower`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/FormalDegree/FiPmatEqFiOneSmulPmat.lean#L93). Descriptions are in the pack.

**D2:** For a sequence of i.i.d. random variables taking values in a Polish space, the empirical measure satisfies a large deviation principle in the weak topology with good rate function given by the relative entropy (Kullback-Leibler divergence) with respect to the common law.

Answer: no match found.

**D3:** If X_n satisfies an LDP with good rate function I and F is bounded continuous, then lim (1/n) log E[exp(n F(X_n))] = sup_x (F(x) - I(x)) (Varadhan's lemma).

Answer: no match found.

**D4:** If the scaled cumulant generating function exists as a limit, is finite and differentiable everywhere, then the Gärtner-Ellis theorem gives an LDP with the Legendre-Fenchel transform as rate function.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`convex_and_differentiableOn_tsum_cexp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L98), [`differentiableAt_of_tendstoLocallyUniformly_directional`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/RallisInnerProduct/ExistsCommonLevelSobolevBoundWeilCompact.lean#L449), [`hasFDerivAt_lim`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/ConjugationInvariantSingularPotential.lean#L131). Descriptions are in the pack.

**D5:** For a lattice spin system with translation-invariant, absolutely summable interaction, the canonical pressure is the Legendre transform of the microcanonical entropy; the ensembles are equivalent at points where entropy is strictly concave/differentiable in energy.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement bundles two facts: the Legendre-transform relation, and an equivalence-of-ensembles claim. The second part is too vague to check. It does not say in what sense the ensembles are equivalent (thermodynamic, macrostate, or measure-level), and the condition "strictly concave/differentiable" leaves unclear which hypothesis is required. A precise statement, proposed by a model: For a translation-invariant, absolutely summable interaction on Z^d with finite single-spin space, the specific microcanonical entropy s(u) exists and is concave in the energy density u. The pressure satisfies p(β) = sup_u [s(u) − βu], and s is in turn recovered from p by the inverse Legendre transform. If u lies in the interior of the domain of s and β belongs to the superdifferential ∂s(u), then every limit point of the microcanonical measures at energy u is a translation-invariant Gibbs measure for βΦ. In particular, the ensembles are equivalent at energies where s is strictly concave, i.e. where u does not lie inside a phase-coexistence segment. Not yet confirmed by a person of the field.

### Phase transitions and gibbs measures

**E1:** If the Dobrushin interdependence matrix has the sum over x of C(x,y) < 1 (or an equivalent norm bound), then there is a unique Gibbs measure.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines C(x,y) or the specification it is built from. It does not say the bound must hold uniformly, i.e. as a supremum strictly below 1, and 'or an equivalent norm bound' is too vague to check. It also leaves out the standing assumptions needed for a Gibbs measure to exist (a quasilocal specification on a standard Borel spin space). A precise statement, proposed by a model: Let γ be a quasilocal specification on a countable set S with standard Borel spin space. Let C(x,y) = sup over configurations ω, ω' that agree off y of the total variation distance between γ_x(·|ω) and γ_x(·|ω'), measuring the influence of site y on the conditional law at x. If sup_x Σ_y C(x,y) < 1 (Dobrushin's condition; the transposed condition sup_y Σ_x C(x,y) < 1 also suffices), then γ admits exactly one Gibbs measure. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`row_le_op`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/ExistsUniqueHaarDensityAtIdentity.lean#L99). Descriptions are in the pack.

**E2:** For the two-dimensional nearest-neighbor ferromagnetic Ising model at zero external field and sufficiently low temperature, the infinite-volume Gibbs measures obtained with plus and minus boundary conditions are distinct, so a phase transition occurs.

Answer: no match found.

**E3:** Mermin-Wagner: for 2D systems with continuous symmetry and sufficiently short-range interactions, all Gibbs measures (not only the translation-invariant ones) are invariant under the symmetry group.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The conclusion that every Gibbs measure, not only the translation-invariant ones, is symmetric is a genuine theorem (Dobrushin–Shlosman, Pfister; Georgii Ch. 9). But the statement leaves its key hypotheses vague: 'continuous symmetry' should be the action of a compact connected Lie group on the single-spin space, and 'sufficiently short-range' needs a concrete decay or summability condition. Long-range couplings decaying like |x|^{-α} with α ≤ 4 can break the symmetry in 2D, so the decay condition matters. A precise statement, proposed by a model: Let a compact connected Lie group G act (smoothly) on the standard single-spin space E. Let Φ be a G-invariant, translation-invariant interaction on Z^2 that satisfies the smoothness and summability conditions of Georgii Thm. 9.2, e.g. Σ_{A∋0} |A|·diam(A)^2·||Φ_A|| < ∞, or for pair interactions Σ_x |x|^2 J(x) < ∞. Then every Gibbs measure for Φ is invariant under the action of G. Not yet confirmed by a person of the field.

**E4:** For a quasilocal specification, the set of Gibbs measures is convex and compact, a simplex, and each Gibbs measure has a unique decomposition over extreme points; it is nonempty for compact single-spin spaces.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Compactness of the set of Gibbs measures does not hold for every quasilocal specification. Georgii obtains it, along with nonemptiness, only under compactness or Feller-type conditions on the single-spin space. Convexity and the simplex/unique extremal decomposition hold more generally, for standard Borel spin spaces. A precise statement, proposed by a model: For a specification γ on a standard Borel single-spin space, G(γ) is convex and is a simplex: every μ in G(γ) has a unique representation as a mixture of extreme Gibbs measures. If moreover the single-spin space is compact metric and γ is quasilocal (Feller), then G(γ) is nonempty and compact in the weak (local) topology. Not yet confirmed by a person of the field.

**E5:** Pirogov-Sinai theory: for finite-range interactions with a Peierls condition on the ground states, at low temperature the extreme periodic Gibbs measures are in bijection with the ground states that have minimal truncated free energy.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out the standing hypotheses of the theory. It needs finitely many periodic ground states, a translation-invariant (or periodic) interaction, and a small enough temperature. It also uses "truncated free energy" without defining it, and "bijection with the extreme periodic Gibbs measures" requires the completeness result (Zahradník), which goes beyond the basic theorem that each stable ground state yields a distinct extremal periodic Gibbs measure. A precise statement, proposed by a model: Let Φ be a translation-invariant finite-range interaction on Z^d (d≥2) with finitely many periodic ground states satisfying the Peierls condition. Then there is β0 such that for β>β0 one can define truncated free energies f_q for each ground state q. For each q with f_q = min_r f_r there is an extremal periodic Gibbs measure μ_q, a small perturbation of the ground state q, and these μ_q are distinct. By the completeness theorem, every periodic Gibbs measure is a convex combination of the μ_q. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`common_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ExactOfSpan.lean#L140). Descriptions are in the pack.

### Gibbs variational principle

**R1:** Translation-invariant Gibbs measures are exactly the equilibrium states, that is, the minimizers of the free-energy density functional (energy density minus temperature times entropy density).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not name the setting the variational principle needs: a lattice Z^d, a suitable single-spin space (e.g. finite), and a translation-invariant, absolutely summable interaction potential. It also leaves unsaid that the minimization is over translation-invariant probability measures; without these the free-energy density functional is not even defined, and the equivalence is not guaranteed. A precise statement, proposed by a model: Let Φ be a translation-invariant, absolutely summable potential on the lattice Z^d with finite (or standard Borel with suitable a priori measure) single-spin space, at inverse temperature β. Then a translation-invariant probability measure μ is a Gibbs measure for βΦ if and only if it minimizes, over all translation-invariant probability measures, the free-energy density functional ∫ f_Φ dμ − β^{-1} h(μ) (energy density minus temperature times specific entropy), i.e. attains equality with the pressure. Not yet confirmed by a person of the field.

### Cluster expansion

**R2:** At high temperature or small activity, the cluster expansion converges (Kotecký-Preiss criterion), giving analytic pressure and exponential decay of correlations.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say which system it covers (e.g. a polymer model, or a lattice spin system with a finite-range or summable interaction). It names the Kotecký–Preiss criterion without stating it, and it presents a smallness condition as automatic 'at high temperature'. It also bundles convergence, analyticity of the pressure and decay of correlations into one claim, so as written it cannot be checked. A precise statement, proposed by a model: For an abstract polymer model with complex weights w(γ) and a symmetric incompatibility relation, suppose there is a function a ≥ 0 on polymers such that for every polymer γ, Σ_{γ' incompatible with γ} |w(γ')| e^{a(γ')} ≤ a(γ) (Kotecký–Preiss). Then the cluster expansion of log Z_Λ converges absolutely and uniformly in Λ, and for every γ, Σ_{clusters X incompatible with γ} |Ψ(X)| ≤ a(γ). Consequently, for a lattice spin system with a finite-range (or suitably summable) interaction at sufficiently high temperature or small activity, where the polymer weights are small enough for this condition to hold, the pressure is analytic in the parameters and truncated correlations decay exponentially. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`sum_over_dyadic_shells`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/SummableOfSupport.lean#L178), [`tprod_inv_one_sub_pos_and_le_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/IntegralEqClassSumOfHom.lean#L53), [`tsum_exhaust`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/UnramifiedWhittaker/CFinal.lean#L1149). Descriptions are in the pack.

### Random cluster representation

**R3:** The Fortuin-Kasteleyn representation expresses Potts and Ising correlations via percolation-type clusters, and gives the FKG property.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It does not say what the representation is, which parameters it uses, or what correlation identity it gives. It also leaves out the hypothesis needed for the FKG property: the random-cluster measure satisfies FKG only for q ≥ 1, not in general. A precise statement, proposed by a model: On a finite graph G, let the q-state Potts model (integer q ≥ 2) have inverse temperature β, and let p = 1 − e^{−β}. The Edwards–Sokal coupling then couples the Potts measure to the random-cluster measure φ_{p,q}, and for vertices x, y: P(σ_x = σ_y) − 1/q = (1 − 1/q) φ_{p,q}(x ↔ y). The Ising model is the case q = 2. For every q ≥ 1, φ_{p,q} satisfies the FKG lattice condition and is therefore positively associated. Not yet confirmed by a person of the field.

### Griffiths inequalities

**R4:** For ferromagnetic Ising models, correlations are nonnegative and increase with the couplings and fields.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement restricts only the couplings and leaves the external fields free in sign. Griffiths' inequalities need all fields to be nonnegative as well. "Correlations" also needs to be read as the moments ⟨σ_A⟩, and "increase" as "are nondecreasing". A precise statement, proposed by a model: For an Ising model on a finite set with Hamiltonian H = −Σ_A J_A σ_A, where σ_A = ∏_{i∈A} σ_i and all J_A ≥ 0 (this includes pair couplings J_ij ≥ 0 and fields h_i ≥ 0), the Gibbs expectations satisfy ⟨σ_A⟩ ≥ 0 (GKS I) and ⟨σ_Aσ_B⟩ ≥ ⟨σ_A⟩⟨σ_B⟩ (GKS II). Hence each ⟨σ_A⟩ is nonnegative and nondecreasing in every J_B and h_i, and these properties pass to infinite-volume limits. Not yet confirmed by a person of the field.

### Sanov cramér equivalence

**R5:** The Gibbs conditioning principle and the equivalence of ensembles follow from Sanov's theorem.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is a methodological remark, not a checkable theorem. It does not state what the Gibbs conditioning principle or ensemble equivalence asserts, or under what hypotheses. In Dembo–Zeitouni the derivation needs more than Sanov's theorem: the conditioning set must be closed and convex, I-continuous (infimum of relative entropy over its interior equal to that over its closure, and finite), and the minimizer must be unique. A precise statement, proposed by a model: Let Y_1, Y_2, ... be i.i.d. with law μ on a Polish space Σ, and let L_n be their empirical measure. Let A be a closed convex set of probability measures with inf_{A°} H(·|μ) = inf_{A} H(·|μ) < ∞, so that this infimum has a unique minimizer ν*. Then for each fixed k, the conditional law of (Y_1, ..., Y_k) given L_n ∈ A converges weakly to (ν*)^{⊗k}. In the energy-constraint case A = {ν : ∫U dν ≤ E} (under suitable integrability of U), ν* = e^{-βU} μ / Z(β) is the Gibbs (canonical) measure, which expresses equivalence of the microcanonical and canonical ensembles. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`lintegral_prod_infinitePi`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueStdHermitianFibreProductOfRankGeThre.lean#L37). Descriptions are in the pack.
