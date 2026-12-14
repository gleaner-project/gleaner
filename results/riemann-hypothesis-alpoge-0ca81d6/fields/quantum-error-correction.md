# What the proof holds for quantum error correction

**In short:** Of the 29 facts on this list, the proof holds a full statement for 1 and a special case for 4. For 10 it holds only general lemmas, and for 14 no match was found. On its route, the proof relies on 1 published results that the field uses itself and 1 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 4 | 7 |
| only a lemma that a proof of it could use | 10 | 17 |
| no match found | 14 | 4 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Stabiliser formalism | 7 | 1 | 0 | 1 | 5 |
| Symplectic geometry | 6 | 0 | 4 | 1 | 1 |
| Css codes | 6 | 0 | 0 | 4 | 2 |
| Quantum code bounds | 5 | 0 | 0 | 2 | 3 |
| Linear programming bound | 1 | 0 | 0 | 0 | 1 |
| Hashing bound | 1 | 0 | 0 | 0 | 1 |
| Gottesman-knill theorem | 1 | 0 | 0 | 0 | 1 |
| Hypergraph product codes | 1 | 0 | 0 | 1 | 0 |
| Quantum gilbert-varshamov | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/quantum-error-correction.needs.json` and `packs/quantum-error-correction.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+quantum-error-correction%3A+); the form asks for the same three things.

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

- **A definition:** [UJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SatakeDualWeyl/Statement.lean#L27) [definition that the proof introduces]. The symplectic group Sp(2n, F2), a matrix group preserving the symplectic form J, describes Clifford operations modulo Paulis acting on stabilizer codes. In the proof: a definition of the proof that 9,634 declarations need; its statement needs 3 definitions of the proof.

About objects the field works with, named by both models:

- **Proved in the proof:** [Stone-von Neumann theorem for Heisenberg groups over local fields](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/GlobalTheta/PlaneFormNondegenerate.lean#L59) (Stone, von Neumann). Heisenberg-type group representations over local or finite fields underpin the Weyl-Heisenberg (Pauli) frameworks for qudit stabilizer codes. In the proof: a theorem of the proof has exactly this statement; its statement needs 9 definitions of the proof.

One of the two models named 22 more; they are in `packs/quantum-error-correction.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| A3 | [`heisenberg_weightSpace_finrank`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UniformizationProofs/LineBundleSectionsTorusTorsionWeightSpacesStatement.lean#L119) | full statement | a stronger model, against the Lean statement | not found in the base library by the checks | no |
| B1 | [`exists_compatible_symplectic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L330) | special case | read against the Lean statement | not found in the base library by the checks | no |
| B2 | [`mem_of_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/LagrangianInvariantFormsProportionalFinitePlace.lean#L43) | special case | both models | not found in the base library by the checks | no |
| B3 | [`exists_lagrangian_containing_isotropic_rat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsRationalSymplecticBasisAdaptedCoisotropicStatement.lean#L231) | special case | both models | not found in the base library by the checks | yes |
| B3 | [`lagrangian_completion_sup_smul_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsLagrangianLiftLieSquareZeroHarrisTaylor.lean#L1131) | special case | both models | not found in the base library by the checks | no |
| B5 | [`ker_and_surj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L272) | special case | read against the Lean statement | not found in the base library by the checks | yes |

## Every fact on the list

### Stabiliser formalism

**A1:** Knill-Laflamme conditions: A quantum code with orthogonal projection P onto the codespace can correct a set of errors {E_a} if and only if for all a and b, P E_a^* E_b P = c_{ab} P for some Hermitian matrix of scalars c_{ab}.

Answer: no match found.

**A2:** Discretization of quantum errors: If a quantum error-correcting code can correct a set of errors {E_a}, then it can also correct any error that lies in the complex linear span of {E_a}.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`coef_of_mem`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/PerpSpanRight.lean#L79), [`eq_of_span`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsEquivLift.lean#L217), [`exists_coeff_of_mem_span`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/ComplementaryBlockUnitaryForms.lean#L520), [`exists_coeff_of_mem_span_image`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/StabiliserCovolumeRelevantTermLeHeightPowStatement.lean#L658) and 1 more. Descriptions are in the pack.

**A3:** Stabiliser codespace dimension: Every abelian subgroup S of the n-qubit Pauli group that does not contain -I has order 2^(n-k) for some integer k with 0 <= k <= n, and its joint +1 eigenspace has dimension 2^k.

Answer: a full statement.

- [`heisenberg_weightSpace_finrank`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UniformizationProofs/LineBundleSectionsTorusTorsionWeightSpacesStatement.lean#L119) (a full statement; a stronger model, against the Lean statement; not found in the base library by the checks): Let F be an algebraically closed field and A a finite abelian group whose order is nonzero in F, and let E be a finite-dimensional F-vector space with dim E squared equal to |A|. Suppose Φ assigns to each element of A an invertible linear map on E, with Φ(ab) proportional to Φ(a)Φ(b), a commutation relation given by a pairing e(a,b) in F^× with Φ(a)Φ(b) = e(a,b)Φ(b)Φ(a), and with e nondegenerate. Given a subgroup T of A and a projective representation lam of T on E agreeing with Φ up to scalars, and given the weight spaces Wt(χ) of lam for the characters χ of T, then the weight spaces span E, and each weight space has dimension dim E
- Lemmas that a proof could use (1): [`iSup_jointEigenspace_eq_top`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MultiplicitySpaceSpanFullSphericalHeckeEigenpart.lean#L60). Descriptions are in the pack.

**A4:** A stabiliser code corrects a set of Pauli errors {E_a} iff for all a,b, E_a^* E_b is in S or outside N(S) (outside means not in N(S)). This is standard; the more precise form: E_a^*E_b not in N(S)\S.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The condition is the standard Gottesman criterion, but it is true only up to phases, and the statement does not say so. Read literally, E_a^* E_b (complex conjugate rather than adjoint), or an error set containing both X and -X, gives elements such as -I that lie in N(S)\\S even though the errors are trivially correctable. The statement also leaves S, N(S) and the ambient Pauli group undefined, and the trailing 'this is standard; the more precise form' is redundant commentary. A precise statement, proposed by a model: Let S be an abelian subgroup of the n-qubit Pauli group G_n with -I ∉ S, let C be the code it stabilises, and let N(S) be its normaliser in G_n. Then C corrects a set of Pauli errors {E_a} if, for all a,b, E_a^† E_b ∈ S or E_a^† E_b ∉ N(S). Conversely, when membership in S is taken up to a phase (E_a^†E_b ∈ ⟨iI⟩S), this condition is also necessary. Not yet confirmed by a person of the field.

**A5:** Distance of a stabiliser code: For a stabiliser code with k > 0 logical qubits, stabiliser S, and normalizer N(S), the minimum distance d is the minimum weight of a Pauli operator in N(S) minus S.

Answer: no match found.

**A6:** Clifford group generation: The Clifford group on n qubits, defined as the normalizer of the n-qubit Pauli group in the unitary group U(2^n), is generated up to global phases by the Hadamard, phase, and CNOT gates.

Answer: no match found.

**A7:** No quantum code that can correct (detect) all single-qubit errors, i.e. with local errors, admits a universal transversal logical gate set; transversal gates form a finite group (for finite-dim codes).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out the requirement that the code be nontrivial (dimension at least 2); a one-dimensional code trivially has a 'universal' gate set. It also says the transversal gates form a finite group, but only their logical action is finite: the physical transversal unitaries preserving the code include, for example, arbitrary global phases, so they form an infinite group. A precise statement, proposed by a model: Let a quantum code of dimension at least 2 be encoded in a finite-dimensional space with a tensor-product decomposition into subsystems, and suppose it can detect arbitrary errors on any single subsystem. Then the logical operations implementable by transversal unitaries (products of unitaries acting on the individual subsystems) form a finite set, up to global phase, so the transversal logical gates cannot be universal. Not yet confirmed by a person of the field.

### Symplectic geometry

**B1:** The n-qubit Pauli group modulo its center {±1, ±i} is isomorphic to F_2^(2n), and two Paulis commute iff their symplectic inner product is 0.

Answer: a special case.

- [`exists_compatible_symplectic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L330) (a special case; read against the Lean statement; not found in the base library by the checks): Let F be a field, and let (ζₙ) be a compatible family of roots of unity in F, with ζₙ a primitive n-th root of unity for each n ≥ 1 and ζₙₘᵐ = ζₙ. Given a family of abelian groups G(n) with nondegenerate, bi-multiplicative pairings e_n and compatible projections, each G(n) ≅ (ℤ/n)^{2g} and the pairings are compatible with the projections, then there exist homomorphisms ev_n from (ℤ^g × ℤ^g) onto G(n) whose kernels are exactly the multiples of n, that commute with the projections, and that carry the standard symplectic form to the pairing ζₙ raised to the power of the symplectic pairing.
- Lemmas that a proof could use (3): [`exists_level`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L200), [`exists_pairs`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L127), [`nonempty_equiv_of_basis`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DegenerationProofs/AbelianPartValuesTorsionPairingSeparationIntegra.lean#L35). Descriptions are in the pack.

**B2:** Symplectic representation of stabiliser codes: An [[n, k, d]] stabiliser code corresponds to an (n-k)-dimensional totally isotropic subspace C of F_2^(2n) with respect to the symplectic inner product, where the normalizer corresponds to the symplectic dual C^perp and d is the minimum symplectic weight of a vector in C^perp minus C.

Answer: a special case.

- [`mem_of_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/LagrangianInvariantFormsProportionalFinitePlace.lean#L43) (a special case; judged by both models; not found in the base library by the checks): Let k be a field and κ a finite index set. Let Λ be a subspace of pairs of vectors (x, y) in k^κ × k^κ that is isotropic with respect to the form (x, y)·(x', y') ↦ x·y' − x'·y, and whose dimension equals the cardinality of κ. Then any pair w that is orthogonal to Λ under this form belongs to Λ.
- Lemmas that a proof could use (3): [`finrank_add_finrank_orthogonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/MaximalIsotropicDoubledGraphOrIsotropic.lean#L34), [`finrank_le_of_isotropic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeisenbergInvariantFormVanishesLagrangianTest.lean#L24), [`mem_of_annihilates`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsPolarizationCrystalFormPerfectSelfAnnihila.lean#L91). Descriptions are in the pack.

**B3:** Symplectic basis extension: Any totally isotropic subspace of a finite-dimensional symplectic vector space over a finite field can be extended to a maximal totally isotropic (Lagrangian) subspace of half the ambient dimension.

Answer: a special case.

- [`exists_lagrangian_containing_isotropic_rat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsRationalSymplecticBasisAdaptedCoisotropicStatement.lean#L231) (a special case; judged by both models; not found in the base library by the checks): Let g and r be natural numbers with r = 2g, and let M be an r-by-r rational matrix that is skew-symmetric and nonsingular. For any subspace I of the rational vector space of dimension r that is isotropic for the form given by M, there exists a subspace L containing I that is also isotropic and has dimension g.
- [`lagrangian_completion_sup_smul_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsLagrangianLiftLieSquareZeroHarrisTaylor.lean#L1131) (a special case; judged by both models; not found in the base library by the checks): Let C be a commutative ring, I an ideal of C, H a finitely generated projective C-module, O a ring acting on H through a ring homomorphism into the endomorphisms of H, and bar an involution on O. Let phi be an alternating bilinear form on H that is compatible with the O-action via bar, let e be an idempotent endomorphism of H commuting with the O-action and satisfying a skew-adjointness relation with respect to phi, and let phi be bijective. Given a submodule F containing I times H and satisfying suitable closure conditions relative to I and e, and given submodules G and M of H with trivial intersection, sum equal to the image of e, and an O-stable G, with G plus (I times H intersected with the image of e) equal to F intersected with the image of e, then there exists a submodule E
- Lemmas that a proof could use (1): [`enlarge_step`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/OrbitalBoundsConclusion/WittExtensionTheorem.lean#L239). Descriptions are in the pack.

**B4:** Symplectic group action: The Clifford group on n qubits modulo the Pauli group and global phases is isomorphic to the symplectic group Sp(2n, F_2), which acts transitively on the nonzero vectors of F_2^(2n).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`bijective_of_symp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/LeviDeterminants/MixedModels/AdaptC.lean#L32), [`exists_symplectic_rows`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/ExistsSymplecticActionOfPeriodLatticeMap.lean#L15), [`induced_trivial_iso_permutation`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/TorsionBoundsChains/Shapiro.lean#L47), [`span_orbit`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Lemmata/RankOneOrbitForms/RankOneForm.lean#L28). Descriptions are in the pack.

**B5:** For odd prime p, the n-qudit Weyl-Heisenberg group modulo its center is isomorphic to F_p^(2n) with commutation given by the symplectic form (up to phases ω^form).

Answer: a special case.

- [`ker_and_surj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L272) (a special case; read against the Lean statement; not found in the base library by the checks): Let F be a field, ζ a primitive n-th root of unity in F with n > 0, and G an additive abelian group equipped with a pairing e: G × G → F^× that is multiplicative in the first argument and satisfies e(ev a, ev b) = ζ^(a₁·b₂ − a₂·b₁) for a homomorphism ev from pairs of integer g-vectors to G. The statement asserts that two pairs a, b have the same image under ev exactly when a − b is an integer multiple n·e' of some integer-vector pair, and that ev is surjective onto G.
- Lemmas that a proof could use (2): [`exists_compatible_symplectic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L330), [`exists_level`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L200). Descriptions are in the pack.

**B6:** B(z) = (K/2^n)(1+3z)^n A((1-z)/(1+3z)) where K=2^k, with A the weight enumerator of the stabiliser and B of the normalizer; equivalently the normalizer enumerator is (2^n/... ) rescaled by |S|=2^(n-k).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The main identity is right for stabiliser codes, but A and B are never defined: it should say they are the counts of Pauli elements of each weight, taken modulo phase, written as A(z)=Σ A_j z^j. The trailing 'equivalently … (2^n/... ) rescaled by |S|=2^(n-k)' clause is garbled and cannot be checked as written. A precise statement, proposed by a model: For an [[n,k]] stabiliser code with stabiliser S (|S|=2^{n-k}) and normaliser N(S) (|N(S)|=2^{n+k}), let A_j and B_j be the numbers of elements of weight j in S and N(S), counted modulo phases, with A(z)=Σ_j A_j z^j and B(z)=Σ_j B_j z^j. Then B(z) = (1/|S|)(1+3z)^n A((1-z)/(1+3z)) = (2^k/2^n)(1+3z)^n A((1-z)/(1+3z)); in homogeneous form, B(x,y) = 2^{-(n-k)} A(x+3y, x−y). Not yet confirmed by a person of the field.

### Css codes

**C1:** Given C_2 ⊆ C_1 classical codes, with C_2^perp... the CSS code has parameters [[n, k_1 - k_2, d]] with d >= min(d(C_1\C_2), d(C_2^perp\C_1^perp)).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The hypothesis is cut off ("with C_2^perp..."). The statement also never says that C_1 and C_2 are binary linear codes of length n with dimensions k_1 and k_2, so n, k_1 and k_2 are undefined. The distance bound itself is correct; in fact it holds with equality when d(C_1\\C_2) is read as the minimum weight of a word in C_1 but not in C_2. A precise statement, proposed by a model: Let C_2 ⊆ C_1 ⊆ F_2^n be binary linear codes of dimensions k_2 < k_1. The CSS code CSS(C_1, C_2) is an [[n, k_1 − k_2, d]] stabilizer code with d = min{wt(c) : c ∈ (C_1 \\ C_2) ∪ (C_2^⊥ \\ C_1^⊥)}. In particular, d ≥ min(d(C_1), d(C_2^⊥)). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`finrank_add_le_of_perp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/LeviChartRegularityStatementHolds.lean#L78). Descriptions are in the pack.

**C2:** Dual-containing CSS codes: If C is a classical [n, k, d] linear code over F_2 that contains its dual C^perp, then C and C^perp define an [[n, 2k - n, d']] CSS code with minimum distance d' >= d.

Answer: no match found.

**C3:** GF(4) additive code equivalence: A binary stabiliser code of length n is equivalent to an additive code over F_4 of length n that is self-orthogonal with respect to the trace-alternating inner product tr(x y^2 + x^2 y).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The form as written is identically zero, so the self-orthogonality condition excludes nothing. For x, y in F_4 the element x y^2 + x^2 y = tr(x y^2) already lies in F_2, and the trace F_4→F_2 of any element of F_2 is a + a^2 = 0. The correct symplectic form is the trace-Hermitian product sum_i tr(u_i v̄_i) = sum_i (u_i v_i^2 + u_i^2 v_i), with no extra trace applied, and the statement also omits the sum over the n coordinates. A precise statement, proposed by a model: Identify Paulis X, Z, Y with ω, ω̄, 1 in F_4 (mod phases). An [[n,k]] binary stabiliser code then corresponds to an additive (F_2-linear) code C ⊆ F_4^n with 2^{n-k} codewords that is self-orthogonal under the trace-Hermitian inner product u * v = sum_{i=1}^n tr(u_i v_i^2) = sum_i (u_i v_i^2 + u_i^2 v_i). Equivalently, the stabiliser is abelian iff C ⊆ C^{⊥*}. Not yet confirmed by a person of the field.

**C4:** CSS transversal CNOT: For any CSS code, applying bitwise CNOT gates between corresponding physical qubits of two codeblocks implements a transversal logical CNOT gate between the encoded logical qubits.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`transv_kills`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsTranslateInCell.lean#L14). Descriptions are in the pack.

**C5:** A CSS code corresponds to a 3-term chain complex F_2^{m_Z}→F_2^n→F_2^{m_X}, with qubits on the middle term and logicals given by homology/cohomology H_1.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what the two boundary maps are: they should be H_Z^T and H_X. It also leaves m_Z and m_X undefined and does not say which logical operators correspond to homology and which to cohomology, so the claimed correspondence cannot be checked as written. A precise statement, proposed by a model: Let a CSS code on n qubits have X-check matrix H_X (m_X × n) and Z-check matrix H_Z (m_Z × n) over F_2 with H_X H_Z^T = 0. It corresponds to the chain complex F_2^{m_Z} --H_Z^T--> F_2^n --H_X--> F_2^{m_X}, with qubits on the middle term. Logical Z operators are classes in H_1 = ker H_X / im H_Z^T, logical X operators are classes in the cohomology H^1 = ker H_Z / im H_X^T, and the number of logical qubits is k = dim H_1 = n − rank H_X − rank H_Z. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (7): [`finrank_baseChange_homology_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CoherentCohomologyProofs/ProjectiveOfIsLocallyConstantFinrankFiber.lean#L240), [`finrank_homology_add_finrank`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CoherentCohomologyProofs/ProjectiveOfIsLocallyConstantFinrankFiber.lean#L224), [`finrank_homology_add_finrank_range`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CoherentCohomologyProofs/ProjectiveOfIsLocallyConstantFinrankFiber.lean#L214), [`finrank_ker_mulVecLin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/IndefiniteReal/FinitePlaces/ExistsSmulOfMapResidueEqZero.lean#L130) and 3 more. Descriptions are in the pack.

**C6:** Triorthogonality: for rows of the matrix of X-stabilisers and logical X operators, the pairwise overlaps are even and triple overlaps are even; this is sufficient for transversal T (with suitable conditions), not necessary in general.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The definition leaves out the weight-parity conditions in Bravyi–Haah: logical-X rows must have odd weight and stabiliser rows even weight. Without them, even pairwise and triple overlaps do not give a logical T. The phrase "with suitable conditions" is too vague to check, and it does not say which code is meant (stabilisers taken from G0, and from the orthogonal complement of G for Z) or what transversal T implements. A precise statement, proposed by a model: A binary matrix G whose rows split into G1 (k odd-weight rows) and G0 (even-weight rows) is triorthogonal if every pair and every triple of distinct rows has even overlap. For the CSS code with X-stabilisers G0, logical X operators G1 and Z-stabilisers spanned by the orthogonal complement of the row space of G, transversal T^{⊗n} implements a logical T or T† on each of the k logical qubits, up to a Clifford correction. Triorthogonality is sufficient for this but not necessary. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`gram_three`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IdemExTrans.lean#L518). Descriptions are in the pack.

### Quantum code bounds

**D1:** Quantum Singleton bound: Any [[n, k, d]] quantum error-correcting code satisfies n - k >= 2(d - 1).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`finrank_add_le_finrank_range_add_of_comap_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/HyodoStatement.lean#L735). Descriptions are in the pack.

**D2:** Quantum Hamming bound: Any non-degenerate [[n, k, d]] quantum code over a q-dimensional qudit alphabet with t = floor((d - 1) / 2) satisfies q^k sum_{j=0}^t binom(n, j) (q^2 - 1)^j <= q^n.

Answer: no match found.

**D3:** If sum_{j=1}^{d-1} binom(n,j)3^j < (2^(n+k)-1)... i.e. (2^{n+k}-1)/(2^{n}-1)... stabiliser codes exist when binom-sum < 2^(n-k) up to normalisation.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is garbled and does not state a single condition. It offers a ratio (2^{n+k}-1)/(2^n-1) that is not the bound, then a vague 'binom-sum < 2^(n-k) up to normalisation'. The code parameters n, k, d are never introduced, so no precise inequality can be checked. A precise statement, proposed by a model: (Quantum Gilbert–Varshamov bound, Calderbank–Rains–Shor–Sloane; normalization recalled from the counting argument, not checked against the paper.) For integers n > k ≥ 0 and d ≥ 2, an [[n,k,d]] qubit stabilizer code exists whenever ((2^{n+k} − 1)/(2^{2n} − 1)) · Σ_{j=1}^{d−1} 3^j C(n,j) < 1. A sufficient form of this condition is Σ_{j=1}^{d−1} 3^j C(n,j) < 2^{n−k}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`sum_choose_mul_pow_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/SumNumBlockSetsMulGammaTwoSidedBounds.lean#L121). Descriptions are in the pack.

**D4:** Asymptotic quantum Gilbert-Varshamov bound: For any relative distance delta in (0, 3/4), there exists an infinite family of [[n, k, d]] stabiliser codes with rate R = k/n and d/n >= delta satisfying R >= 1 - H_2(delta) - delta log_2(3), where H_2 is the binary entropy function.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The range δ ∈ (0, 3/4) is wrong. For stabiliser codes the quantum Singleton bound gives d ≤ n/2 + 1, so no infinite family can have d/n ≥ δ when δ > 1/2. The GV right-hand side is only positive, and the bound only meaningful, for δ below about 0.189. A precise statement, proposed by a model: For every δ with 0 < δ < δ_GV ≈ 0.189, where δ_GV is the root of 1 − H_2(δ) − δ log_2 3 = 0, there exist infinite families of [[n, k, d]] stabiliser codes with d/n ≥ δ and rate k/n ≥ 1 − H_2(δ) − δ log_2 3 − o(1), where H_2 is the binary entropy function. Not yet confirmed by a person of the field.

**D6:** For any quantum code, the shadow enumerator S(z) = (1/K)(1+3z)^n A((z-1)/(1+3z)) has non-negative coefficients (Rains).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The polynomial A, and the symbols n and K, are never defined. The inequality only holds when A(z) = Σ A_i z^i is Rains' (first) quantum weight enumerator of an ((n,K)) code with A_i ≥ 0. Without that definition the claim cannot be checked. The prefactor 1/K is not Rains' normalization (his is a power of 2 times a constant), though any positive constant leaves non-negativity unaffected. A precise statement, proposed by a model: Let Q be an ((n,K)) quantum code with projector P, and let A(z) = Σ_i A_i z^i be its Rains weight enumerator, where A_i = (1/K^2) Σ_{wt(E)=i} |Tr(EP)|^2 over n-qubit Pauli errors E. Then the shadow enumerator S(z) = c (1+3z)^n A((z-1)/(1+3z)), for a positive normalization constant c, has non-negative coefficients (Rains). Not yet confirmed by a person of the field.

### Linear programming bound

**R1:** Quantum LP bound: A_j, B_j, S_j nonnegative with A_0=1, B_j>=A_j, B_j=A_j for j<d, and MacWilliams transform constraints.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement only lists constraints. It never says what A_j, B_j and S_j are (the stabilizer, normalizer and shadow weight distributions of a code with given n, k), never gives the MacWilliams and shadow transforms, and never states a conclusion about the existence of codes. A precise statement, proposed by a model: If an additive [[n,k,d]] quantum code exists, let A_j and B_j be the number of weight-j elements in its stabilizer S and its normalizer S^⊥, so A(x,y)=Σ A_j x^{n-j} y^j and B(x,y) similarly, and let S_j be the coefficients of S(x,y)=2^{-(n-k)}A(x+3y,y-x). Then A_0=B_0=1, Σ_j A_j=2^{n-k}, B(x,y)=2^{-(n-k)}A(x+3y,x-y), B_j≥A_j≥0 for all j, B_j=A_j for 1≤j<d, and S_j≥0. Hence if this linear system in A_j, B_j, S_j has no solution, no such code exists. Not yet confirmed by a person of the field.

### Hashing bound

**R2:** Random stabiliser codes achieve rate 1 - H(p) - p log2 3 on the depolarising channel.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The formula depends on a parametrisation of the depolarising channel that the statement never fixes. It holds when X, Y and Z each occur with probability p/3; under the other common convention, ρ ↦ (1−p)ρ + p I/2, it is wrong. Also, H is not defined, and 'achieve rate R' should say that every rate below R is achievable with error probability vanishing as n → ∞, not that R itself is attained. A precise statement, proposed by a model: Consider the depolarising channel that leaves a qubit unchanged with probability 1−p and applies each of X, Y, Z with probability p/3. For every R < 1 − H(p) − p log2 3, where H is the binary entropy, there exist [[n, k]] stabiliser codes with k/n ≥ R whose block error probability tends to 0 as n → ∞; random stabiliser codes have this property with high probability (the hashing bound). Not yet confirmed by a person of the field.

### Gottesman-knill theorem

**R3:** Clifford circuits with Pauli measurements on stabiliser inputs are efficiently classically simulable.

Answer: no match found.

### Hypergraph product codes

**R4:** Hypergraph product of two classical codes gives a quantum LDPC CSS code with k=k1k2+k1^Tk2^T and distance min(d1,d2).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The distance claim leaves out the transpose codes. The hypergraph product has distance min(d1, d2, d1^T, d2^T), where d_i^T is the distance of ker H_i^T. This can be smaller than min(d1, d2) when the parity-check matrices have redundant rows. The symbols k1^T and k2^T are also used without definition, and LDPC-ness requires sparse input check matrices. A precise statement, proposed by a model: For classical codes with parity-check matrices H_i (m_i × n_i), let k_i, d_i be the dimension and distance of ker H_i, and k_i^T, d_i^T those of ker H_i^T (with d_i^T = ∞ if k_i^T = 0). The hypergraph product is a CSS code [[n1n2 + m1m2, k1k2 + k1^T k2^T, min(d1, d2, d1^T, d2^T)]], and it is LDPC whenever H1 and H2 have bounded row and column weights. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`finrank_ker_mulVecLin`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/IndefiniteReal/FinitePlaces/ExistsSmulOfMapResidueEqZero.lean#L130), [`finrank_leftKer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CompactnessStatement.lean#L259), [`kroneckerMap_mul_mulVec_eq_mul_mul_transpose`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/LatticeBasics/ExistsIsGauss.lean#L137). Descriptions are in the pack.

### Quantum gilbert-varshamov

**R5:** Existence of degenerate codes with rate approaching hashing bound.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is a phrase, not a checkable theorem. It names no channel, no definition of the hashing bound, and no precise claim (approach versus exceed, which noise range). It also misattributes the result: Calderbank–Shor 1996 gives a rate bound for nondegenerate CSS codes, while the degenerate-code result on the hashing bound is DiVincenzo–Shor–Smolin 1998. A precise statement, proposed by a model: For the depolarizing channel with error probability p, random stabilizer codes achieve every rate below the hashing bound 1 − H2(p) − p·log2 3; Calderbank–Shor (1996) showed that, for the channel flipping each qubit independently with probability p, CSS codes achieve asymptotic rate 1 − 2H2(p). DiVincenzo–Shor–Smolin (1998) showed that degenerate codes (random stabilizer codes concatenated with repetition codes) achieve positive rates strictly above the hashing bound for p near the bound's zero (≈0.189), so the hashing bound is not the quantum capacity. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`poly_U`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GrowthBounds/BinomialRatio/CoarseDegreeAlternative.lean#L44). Descriptions are in the pack.
