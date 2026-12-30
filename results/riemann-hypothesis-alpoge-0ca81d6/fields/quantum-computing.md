# What the proof holds for quantum computing and quantum algorithms

**In short:** Of the 29 facts on this list, the proof holds a full statement for 0 and a special case for 1. For 11 it holds only general lemmas, and for 17 no match was found. On its route, the proof relies on 1 published results that the field uses itself and 4 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 1 | 4 |
| only a lemma that a proof of it could use | 11 | 14 |
| no match found | 17 | 11 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Quantum circuits | 5 | 0 | 0 | 2 | 3 |
| Quantum fourier transform | 5 | 0 | 0 | 3 | 2 |
| Hidden subgroup problems | 5 | 0 | 1 | 2 | 2 |
| Quantum walks | 4 | 0 | 0 | 0 | 4 |
| Quantum complexity | 5 | 0 | 0 | 2 | 3 |
| Grover search | 1 | 0 | 0 | 1 | 0 |
| Bqp containments | 1 | 0 | 0 | 0 | 1 |
| Hidden subgroup dihedral | 1 | 0 | 0 | 0 | 1 |
| Quantum query composition | 1 | 0 | 0 | 1 | 0 |
| Element distinctness | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/quantum-computing.needs.json` and `packs/quantum-computing.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+quantum-computing%3A+); the form asks for the same three things.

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

- **A definition:** [UJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SatakeDualWeyl/Statement.lean#L27) [definition that the proof introduces]. Unitary groups U(n), defined by g* g = I with complex conjugation as σ, are the groups of quantum gates. In the proof: a definition of the proof that 9,634 declarations need; its statement needs 3 definitions of the proof.

About objects the field works with, named by both models:

- **A definition:** [IsHaarOn](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/HermitianCurvature/StatementB.lean#L91) [definition that the proof introduces]. Haar-random unitaries and integration over matrix groups underlie unitary designs, randomized benchmarking and random circuit analysis. In the proof: a definition of the proof that 1,272 declarations need; its statement needs 4 definitions of the proof.
- **Proved in the proof:** [Existence of the real metaplectic (Weil) representation of the symplectic group](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/RealMetaplecticRepresentation.lean#L351). Gaussian unitaries on continuous-variable quantum systems are the metaplectic representation of symplectic transformations, studied as the theoretical basis of bosonic Gaussian quantum computing. In the proof: a theorem of the proof has exactly this statement; its statement needs 16 definitions of the proof.
- **Proved in the proof:** [Metaplectic representation: existence of a double cover with Weil-type action](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/MetaplecticRepresentation.lean#L94). Continuous-variable quantum computation uses symplectic Gaussian unitaries whose Weil-type metaplectic representation underlies their implementation. In the proof: a theorem of the proof has exactly this statement; its statement needs 4 definitions of the proof.
- **Proved in the proof:** [Stone-von Neumann theorem for Heisenberg groups over local fields](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/GlobalTheta/PlaneFormNondegenerate.lean#L59) (Stone, von Neumann). The Heisenberg-Weyl group and its unique irreducible representation underlie the qudit Pauli operators and the finite-field analogue used in stabilizer and Weyl-operator formalisms. In the proof: a theorem of the proof has exactly this statement; its statement needs 9 definitions of the proof.

One of the two models named 49 more; they are in `packs/quantum-computing.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| C3 | [`UpperTheory.V.Ws.H5.fourier`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/WeakShimuraTheory/TwistedFourierKernels/LcOfKer.lean#L69) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |

## Every fact on the list

### Quantum circuits

**A1:** Solovay-Kitaev: if a finite gate set closed under inverses generates a dense subgroup of SU(2), any gate can be approximated to precision epsilon using O(log^c(1/epsilon)) gates, with c approximately 3.97 (c<4); c close to 1 is achievable for some sets.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The first clause is the Solovay–Kitaev theorem (in Nielsen and Chuang's version, c ≈ 3.97). The final clause is a different result that is not part of that theorem or source: O(log(1/ε)) gate counts for special gate sets such as Clifford+T, due to Kliuchnikov–Maslov–Mosca, Ross–Selinger and Harrow–Recht–Chuang. So the statement bundles two facts. A precise statement, proposed by a model: Solovay–Kitaev: if a finite set of gates in SU(2) is closed under inverses and generates a dense subgroup of SU(2), then every U ∈ SU(2) can be approximated to within ε (in operator norm) by a product of O(log^c(1/ε)) gates from the set. Nielsen and Chuang's construction gives c ≈ 3.97, and the approximating sequence can be found efficiently. (Separately, for certain gate sets such as Clifford+T, length O(log(1/ε)) is achievable, which matches the Ω(log(1/ε)) lower bound.) Not yet confirmed by a person of the field.

**A2:** Every unitary operator on n qubits can be decomposed exactly into a finite product of CNOT gates and single-qubit unitary gates.

Answer: no match found.

**A3:** Gottesman-Knill theorem: Any quantum circuit consisting solely of Clifford gates (Hadamard, phase, and CNOT), computational basis state preparations, and computational basis measurements can be simulated classically in polynomial time.

Answer: no match found.

**A4:** No-cloning: no unitary U on H tensor H and fixed state |0> satisfies U(|psi>|0>)=|psi>|psi> for all |psi> in H, when dim H >= 2.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_eigenbasis_of_isometry`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsOrthonormalBasisEigenOfInnerMap.lean#L20), [`inner_of_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Counterexamples/RotationExamples/PhaseBreaksTargetParts.lean#L55). Descriptions are in the pack.

**A5:** Stinespring: every CPTP map on operators of H is realized by a unitary on H tensor E with E initialized in a fixed pure state, followed by tracing out E (dim E at most d^2).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/MinimalPrimeDimensions/FormHeightOneEq.lean#L870). Descriptions are in the pack.

### Quantum fourier transform

**B1:** The quantum Fourier transform on Z/NZ, mapping |j> to (1/sqrt(N)) sum_{k=0}^{N-1} exp(2 pi i j k / N) |k>, is a unitary operator on C^N.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`dm_unit`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/CasimirCoefficients/DecMomentsA.lean#L57), [`uni_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/StableLattices/DecompositionOfIwasawaLeviCartan.lean#L36), [`unitary_of_norm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/ChowFormHeightComparison.lean#L1039), [`unitary_of_norm_preserving`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/VolumeLineBundleLe.lean#L1012). Descriptions are in the pack.

**B2:** If U is a unitary operator with eigenstate |u> and eigenvalue exp(2 pi i phi), then quantum phase estimation with t ancilla qubits outputs an estimate of phi accurate to within 2^{-n} with probability at least 1 - epsilon, provided t = n + ceil(log_2(2 + 1/(2 epsilon))).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bound matches Nielsen and Chuang (Eq. 5.35), but the statement never says that the target register is prepared in the eigenstate |u> or that controlled-U^{2^j} operations are available. It only says that U has an eigenstate. It also leaves implicit that phi is taken in [0,1) and that accuracy is measured modulo 1. A precise statement, proposed by a model: Let U be unitary with eigenvector |u>, U|u> = e^{2 pi i phi}|u> and phi in [0,1). Suppose phase estimation is run with t ancilla qubits, the target register prepared in |u>, and controlled-U^{2^j} gates available for j = 0, ..., t-1. If t = n + ceil(log_2(2 + 1/(2 epsilon))), then the measured t-bit output phi~ satisfies |phi~ - phi| < 2^{-n} (mod 1) with probability at least 1 - epsilon. Not yet confirmed by a person of the field.

**B3:** If x/2^n is a rational approximation to s/r such that |x/2^n - s/r| <= 1/(2 r^2), then s/r appears as a convergent of the continued fraction expansion of x/2^n.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Legendre's theorem (Hardy & Wright, Thm 184) needs the strict inequality |α − s/r| < 1/(2r^2). With the non-strict '≤' as written, s/r can fail to be a convergent of the usual continued fraction expansion of x/2^n. A precise statement, proposed by a model: Let s/r be a rational number with r ≥ 1 and let α = x/2^n. If |α − s/r| < 1/(2r^2), then s/r (in lowest terms) is a convergent of the continued fraction expansion of α. Not yet confirmed by a person of the field.

**B4:** In Shor's order-finding, for each k coprime-or-not in 0..r-1, measuring gives x with |x/Q - k/r| <= 1/(2Q) with probability at least 4/(pi^2 r) per k, so total probability is at least 4/pi^2.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines Q (a power of 2 with N^2 <= Q < 2N^2) or the setup. The constant 4/(pi^2 r) per k is only approximate when r does not divide Q: the register holds about Q/r terms, which gives a bound of the form 4/(pi^2 r)(1 - O(r/Q)), and Shor's paper actually proves at least 1/(3r^2) per state, i.e. at least 1/(3r) per k. A precise statement, proposed by a model: In Shor's order-finding with Q = 2^q, N^2 <= Q < 2N^2, and r the order of a mod N, for each k in {0,...,r-1} the probability of measuring an x with |x/Q - k/r| <= 1/(2Q) is at least 4/(pi^2 r) - O(1/Q) (Shor's bound: at least 1/(3r)), equal to 1/r when r divides Q. Summing over k, the total probability of such an x is at least about 4/pi^2 (at least 1/3 by Shor's bound). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`sum_zmod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/Divisibility/OrbitPlaces.lean#L979). Descriptions are in the pack.

**B5:** The QFT on 2^n states maps |j_1...j_n> to a tensor product of n single-qubit states (|0>+exp(2 pi i 0.j_k...j_n)|1>)/sqrt2, up to qubit ordering.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_piTensor_succ_equiv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ContractsTensorProductChain.lean#L17), [`tprod_expand`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsAdelicReadingDecoratedLatticeForms.lean#L96). Descriptions are in the pack.

### Hidden subgroup problems

**C1:** For a finite Abelian group G, Fourier sampling identifies the hidden subgroup H with high probability using O(log |G|) evaluations of f.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The function f and the hiding condition are never defined: f must be constant on each coset of H and take distinct values on distinct cosets. The statement also does not say that the evaluations are quantum (superposition) queries to f. The O(log|G|) query bound is true once this setup is stated. A precise statement, proposed by a model: Let G be a finite Abelian group, H ≤ G, and f: G → S a function that is constant on each coset of H and distinct on different cosets, accessible by a quantum oracle |g⟩|y⟩ ↦ |g⟩|y⊕f(g)⟩. Then repeated Fourier sampling (prepare a uniform superposition, query f, apply the QFT over G, measure) yields uniformly random characters in H^⊥. After O(log|G|) quantum queries these characters generate H^⊥, and hence determine H, with probability at least 1 − 1/poly(|G|). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`char_mem_of_annihilator`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/ColumnOperationTripleForm.lean#L53), [`exists_addChar_quotient`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/PerfectPairingQuotients.lean#L16), [`tops_sum_gen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/PrimitiveCosets/charsA.lean#L48). Descriptions are in the pack.

**C2:** Ettinger-Hoyer-Knill: for any finite group G, the hidden subgroup problem can be solved with O(log |G|) queries, though post-processing may be exponential time.

Answer: no match found.

**C3:** The regular representation of a finite group G decomposes as a direct sum of irreps, each irrep V_rho appearing with multiplicity dim rho; the Fourier transform is a unitary isomorphism from C[G] onto the direct sum of End(V_rho) (suitably normalized).

Answer: a special case.

- [`UpperTheory.V.Ws.H5.fourier`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/WeakShimuraTheory/TwistedFourierKernels/LcOfKer.lean#L69) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let K be an algebraically closed field of characteristic zero, Q a finite abelian group, and a an element of the group algebra K[Q]. If the K-algebra homomorphism induced by each character χ: Q → K× sends a to zero, then a = 0.
- Lemmas that a proof could use (3): [`alg_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/DetCharacterMemPrincipalCongruenceFixedVectors.lean#L93), [`natCast_mul_sum_trace_conj_eq_mul_trace`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PassIn3AtRealTStatement.lean#L135), [`nonempty_iso_of_character`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/CuspParamOfGreenParametrisation.lean#L99). Descriptions are in the pack.

**C4:** When Fourier sampling is applied to a coset state of a subgroup H of a finite Abelian group G, the resulting character chi is distributed uniformly over the annihilator H^perp of H in the dual group of G.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`annihilator_eq_iso`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/CyclotomicBounds/ClassNumberBounds/ExplicitConstants/SplitCharY.lean#L33), [`card_annihilator_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/CyclotomicBounds/ClassNumberBounds/ExplicitConstants/SplitCharY.lean#L45), [`one_side`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UniformizationProofs/PerfectPairingOrthogonalOfCard.lean#L99), [`sum_out`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MembershipProofs/CyclicAndLine.lean#L23) and 1 more. Descriptions are in the pack.

**C5:** Graph isomorphism for n-vertex graphs reduces to the hidden subgroup problem over S_{2n} (or the wreath product S_n wr S_2), though the standard Fourier sampling approach fails.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The reduction of graph isomorphism to the HSP over S_{2n} or S_n wr S_2 is correct. The clause "the standard Fourier sampling approach fails" is too vague to check: it does not say which measurement model fails, or in what sense. It is also a separate, later result, not part of the reduction. A precise statement, proposed by a model: For connected n-vertex graphs G1, G2, the graphs are isomorphic iff the hidden subgroup Aut(G1 ⊔ G2) ≤ S_n wr S_2 ≤ S_{2n}, hidden by the function π ↦ π(G1 ⊔ G2), contains an element that swaps the two components; so GI reduces to the HSP over these groups. Moore–Russell–Schulman showed that weak Fourier sampling, and strong Fourier sampling measuring single coset states, give exponentially small information about such hidden subgroups. Hallgren et al. showed that any successful measurement must be entangled across Ω(n log n) coset states. Not yet confirmed by a person of the field.

### Quantum walks

**D1:** For the Hadamard walk on Z, the standard deviation of the position after t steps grows linearly in t (about 0.54 t), versus sqrt(t) classically.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Linear growth of the spread holds for every initial coin state, but the constant does not. About 0.54 t (√(1−1/√2) t) is the root-mean-square displacement, which is independent of the coin state. The standard deviation equals this only when the mean is zero, for example with the symmetric coin state (|R⟩+i|L⟩)/√2. Starting from |R⟩ the mean drifts by about 0.29 t and the standard deviation is about 0.45 t; the statement does not specify the initial state. A precise statement, proposed by a model: For the Hadamard walk on Z started at the origin with coin state α|L⟩+β|R⟩, E[X_t²] ~ (1−1/√2) t² for every initial coin state, so the root-mean-square displacement is about 0.54 t. For the symmetric initial coin state (|R⟩+i|L⟩)/√2 the mean is 0, so the standard deviation is about 0.54 t, compared with √t for the simple classical random walk. Not yet confirmed by a person of the field.

**D2:** For reversible P with spectral gap delta, the eigenphases theta of Szegedy's walk W(P) other than the trivial ones satisfy |theta| >= 2 sqrt(delta); the phase gap is quadratically larger than the spectral gap.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The bound needs δ to be the absolute gap 1 − max_{λ≠1}|λ| (or P ergodic or lazy). Under the usual gap 1 − λ₂, an eigenvalue −1 of P produces a nonstationary eigenvalue 1 (phase 0) of W(P) on span(A)+span(B). The statement also leaves "trivial" eigenphases undefined and does not fix the convention for W(P). A precise statement, proposed by a model: Let P be an ergodic reversible Markov chain with absolute spectral gap δ = 1 − max_{λ≠1}|λ|, and let W(P) = ref(B)ref(A) be Szegedy's walk. On span(A)+span(B), the eigenvalues of W(P) are 1 (stationary state) and e^{±2iθ_j} with cos θ_j = λ_j. Hence every nontrivial eigenphase satisfies |2θ_j| ≥ 2√(2δ) ≥ 2√δ, so the phase gap is of order √δ. Not yet confirmed by a person of the field.

**D4:** On the glued-trees graph of depth n, a continuous-time quantum walk from the entrance reaches the exit in time poly(n), whereas any classical algorithm needs exponentially many queries (Childs et al.).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out the conditions the theorem depends on. The graph must be two binary trees whose leaves are joined by a uniformly random cycle (plain leaf-to-leaf gluing admits a polynomial-time classical traversal), and the graph must be given only through an oracle with random vertex names. The quantum walk does not deterministically 'reach' the exit: it finds it with probability at least 1/poly(n) after running for a suitably chosen poly(n) time. A precise statement, proposed by a model: Let G_n be two depth-n binary trees whose 2·2^n leaves are connected by a uniformly random cycle alternating between the trees, with vertices given random labels and accessible only via an adjacency-list oracle, and with the entrance root's name known. A continuous-time quantum walk run for a suitable poly(n) time, followed by a measurement, outputs the exit root's name with probability at least 1/poly(n). By contrast, any classical algorithm making at most 2^{n/6} oracle queries finds the exit with probability at most 4·2^{-n/6}. Not yet confirmed by a person of the field.

**D5:** A continuous-time quantum walk with oracle Hamiltonian on the complete graph finds the marked vertex in time (pi/2)sqrt(N)/ (with suitable gamma = 1/N) with probability 1 - O(1/N).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The Hamiltonian is never specified, and the running time depends on how it is normalised: neither the graph term (Laplacian or adjacency) nor the coefficient of the oracle term is fixed. The time expression "(pi/2)sqrt(N)/" also has a dangling division, so the exact claim cannot be checked as written. A precise statement, proposed by a model: On the complete graph with N vertices and one marked vertex w, take H = -γL - |w><w|, where L is the graph Laplacian and γ = 1/N. Up to an irrelevant multiple of the identity this equals -|s><s| - |w><w|, with |s> the uniform superposition. Starting from |s> and evolving for time t = (π/2)√N, measuring yields w with probability 1 - O(1/N), and in fact probability 1 up to the rounding of t. Not yet confirmed by a person of the field.

### Quantum complexity

**E1:** BBBV lower bound: Any quantum algorithm that searches an unsorted database of N items for a marked item with bounded error requires Omega(sqrt(N)) queries to the database oracle.

Answer: no match found.

**E2:** A quantum algorithm making T queries to an n-bit input has acceptance probability equal to a real multilinear-equivalent polynomial in x of degree at most 2T.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`bwp_sepPoly_fin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LatAll.lean#L84), [`multi_poly`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/RealAdelicFockSpace/PolyGaussOfLines.lean#L532), [`multilinear_diag_poly`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SchroedingerFunctionFockVectorPolynomialGaussian.lean#L110), [`natDegree_aeval_le_totalDegree_of_natDegree_le_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/FieldDegreeLeChowFormDegreeAlgebraicPoint.lean#L58). Descriptions are in the pack.

**E3:** Ambainis adversary bound: for a relation R between f^{-1}(0) and f^{-1}(1) with m, m' minimum degrees and l, l' maximum degrees by index i, Q(f) = Omega(sqrt(m m'/(l l'))).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines l and l'. "Maximum degrees by index i" leaves out the key condition: l is the maximum, over x and i, of the number of related y with x_i ≠ y_i, and l' is the same for y. It also does not say that m and m' are minimum degrees on the sides X and Y of R, or that Q(f) is bounded-error quantum query complexity. A precise statement, proposed by a model: Let f be a Boolean function, X ⊆ f^{-1}(0), Y ⊆ f^{-1}(1), and R ⊆ X×Y such that every x∈X is related to at least m inputs y∈Y and every y∈Y is related to at least m' inputs x∈X. Suppose also that for every x∈X and index i at most l inputs y with (x,y)∈R have x_i≠y_i, and for every y∈Y and index i at most l' inputs x with (x,y)∈R have x_i≠y_i. Then the bounded-error quantum query complexity satisfies Q_2(f) = Ω(√(m m'/(l l'))). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`sparse_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/IsAdmissibleSplittingCharPairMulTwist.lean#L5878). Descriptions are in the pack.

**E4:** Every language decidable by a uniform family of polynomial-size quantum circuits with bounded error is in PSPACE.

Answer: no match found.

**E5:** Simon's problem: classical randomized algorithms require Omega(2^{n/2}) queries; a quantum algorithm solves it with O(n) queries.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bounds are the right ones, but the statement never defines Simon's problem: the oracle, the promise, or what must be output. It also never states the error model for the classical or the quantum algorithm (bounded error versus exact). A precise statement, proposed by a model: Let f:{0,1}^n→{0,1}^n be given as an oracle, with the promise that there is s∈{0,1}^n such that f(x)=f(y) iff x⊕y∈{0,s}; the task is to find s. Any classical randomized algorithm that finds s with bounded error (say success probability ≥ 2/3) needs Ω(2^{n/2}) queries to f. Simon's quantum algorithm finds s with bounded error using O(n) queries plus poly(n) classical post-processing (and an exact version using O(n) queries also exists). Not yet confirmed by a person of the field.

### Grover search

**R1:** Grover's algorithm finds a marked item among N with O(sqrt(N)) queries; amplitude amplification rotates by angle 2 arcsin(sqrt(p)).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement joins two separate facts. It also leaves out that Grover succeeds only with high probability rather than with certainty, and it never defines p (the initial success probability of the state-preparation algorithm A). Both claims are true once these are stated. A precise statement, proposed by a model: (1) If an oracle marks M ≥ 1 of N items, Grover's algorithm makes about (π/4)·sqrt(N/M) oracle queries, which is O(sqrt(N)), and then outputs a marked item with probability at least 1 − M/N; when M is unknown, randomized variants still use O(sqrt(N)) expected queries. (2) Let A be an algorithm whose output is good with probability p = sin²θ. Each amplitude-amplification iterate Q = −A S_0 A^{-1} S_χ rotates the state by angle 2θ = 2·arcsin(sqrt(p)) in the plane spanned by the good and bad components. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`dbl_angle`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/SiegelWeilProof/HolomorphicContinuation/GlobalGaussLaws/LevFUnitary.lean#L67), [`exists_cos_sin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/ArchimedeanWhittaker/FiltrationCocycleLiftCriterion.lean#L118). Descriptions are in the pack.

### Bqp containments

**R2:** BQP is contained in PP and in PSPACE; P is contained in BQP.

Answer: no match found.

### Hidden subgroup dihedral

**R3:** The dihedral hidden subgroup problem is solvable in subexponential time 2^{O(sqrt(log N))} by Kuperberg's algorithm.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The complexity claim matches Kuperberg's result, but the statement never defines N (the dihedral group D_N of order 2N). It also does not say that the algorithm is quantum, or that it needs 2^{O(sqrt(log N))} quantum queries and quantum space as well as time. A precise statement, proposed by a model: For the dihedral group D_N of order 2N, Kuperberg's quantum algorithm (2005) solves the hidden subgroup problem with 2^{O(sqrt(log N))} quantum time, queries and space. This is subexponential in the input size log N. Not yet confirmed by a person of the field.

### Quantum query composition

**R4:** Quantum query complexity equals the general adversary bound up to constants, via the span program and dual adversary characterization.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say which query complexity it means or for what kind of problem. The characterization holds for bounded-error (two-sided, e.g. error 1/3) query complexity of functions, possibly partial. It fails for exact or zero-error complexity, and relations are not covered. The 'general adversary bound' (the adversary bound with negative weights allowed) is also never defined. A precise statement, proposed by a model: For every function f: D → E with D ⊆ Σ^n, partial functions included, the bounded-error quantum query complexity satisfies Q_{1/3}(f) = Θ(ADV^±(f)). Here ADV^±(f) = max_{Γ} ||Γ|| / max_j ||Γ ∘ Δ_j||, maximized over nonzero real symmetric matrices Γ indexed by D with Γ[x,y] = 0 whenever f(x) = f(y). The upper bound comes from Reichardt's span-program and dual-adversary construction (Reichardt 2011; Lee–Mittal–Reichardt–Špalek–Szegedy 2011 for general input and output alphabets). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`dom_span`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/RealGroups/DiscreteSeries/DiscreteSeriesClassification/DiscreteSeriesExhaustion/MatrixCoefficientDecay/HilbertSchmidtDecay/DecayAssembly/EnormAddSqLe.lean#L58). Descriptions are in the pack.

### Element distinctness

**R5:** Element distinctness is solvable with O(N^{2/3}) queries using a quantum walk, which is optimal.

Answer: no match found.
