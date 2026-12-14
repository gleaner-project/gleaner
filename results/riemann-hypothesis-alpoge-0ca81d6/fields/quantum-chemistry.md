# What the proof holds for quantum chemistry and molecular symmetry

**In short:** Of the 30 facts on this list, the proof holds a full statement for 2 and a special case for 6. For 12 it holds only general lemmas, and for 10 no match was found. On its route, the proof relies on 1 published results that the field uses itself and 2 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 2 | 2 |
| a special case | 6 | 12 |
| only a lemma that a proof of it could use | 12 | 15 |
| no match found | 10 | 1 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Point groups and representations | 6 | 2 | 2 | 1 | 1 |
| Character tables and products | 6 | 0 | 2 | 3 | 1 |
| Symmetry and selection rules | 6 | 0 | 0 | 3 | 3 |
| Variational principles | 4 | 0 | 0 | 1 | 3 |
| Many-electron wavefunctions | 3 | 0 | 1 | 1 | 1 |
| Great orthogonality consequences | 1 | 0 | 0 | 1 | 0 |
| Wigner theorem time reversal | 1 | 0 | 0 | 1 | 0 |
| Hellmann-feynman forces | 1 | 0 | 0 | 1 | 0 |
| Hohenberg-kohn variational | 1 | 0 | 0 | 0 | 1 |
| Roothaan secular equation | 1 | 0 | 1 | 0 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/quantum-chemistry.needs.json` and `packs/quantum-chemistry.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+quantum-chemistry%3A+); the form asks for the same three things.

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

- **A definition:** [fixed](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/Definitions/Foundations/SmoothPartStable.lean#L19) [definition that the proof introduces]. Selection rules and symmetry-adapted orbitals use the totally symmetric (invariant) subspace under the molecular point group or site symmetry subgroup. In the proof: a definition of the proof that 1,314 declarations need; its statement needs 1 definitions of the proof.

About objects the field works with, named by both models:

- **Proved in the proof:** [Brauer's theorem on virtual characters: degree-zero induced combination](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/GaloisCohomology₂/BrauerDegreeZero.lean#L12) (Brauer). Brauer's induction theorem underlies the treatment of characters of finite point groups in molecular symmetry, where representations are decomposed via induced characters from subgroups. In the proof: a theorem of the proof has exactly this statement; its statement needs 1 definitions of the proof.
- **Proved in the proof:** [Weyl's branching rule for GL(n) to GL(n-1) and the unitary group](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/PublishedFoundations/FiniteIntertwining.lean#L129) (Weyl). Branching GL(N) to U(n) and GL(n) underlies Gelfand-Tsetlin patterns and symmetry adaptation of many-electron states to subgroup chains used in molecular symmetry analysis. In the proof: a theorem of the proof has exactly this statement; its statement needs 35 definitions of the proof.

One of the two models named 22 more; they are in `packs/quantum-chemistry.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| A3 | [`intertwining_eq_zero_of_isEmpty`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MvZOneEqMapUnivSubst.lean#L65) | full statement | read against the Lean statement | in the base library: follows in a few lines from `Representation.IsIrreducible.instSubsingletonIntertwiningMapOfIsEmptyEquiv` (a proof compiled) | yes |
| A4 | [`scalar_of_commute`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/AbConv.lean#L44) | full statement | both models | in the base library: follows in a few lines from `Representation.IsIrreducible.algebraMap_intertwiningMap_bijective_of_isAlgClosed` (a proof compiled) | no |
| A4 | [`schur_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/CharacterIdempotents/Scalar.lean#L54) | full statement | both models | not found in the base library by the checks; a model names `CategoryTheory.finrank_endomorphism_simple_eq_one` in Mathlib as a more general fact (not certified) | yes |
| A2 | [`semisimple_of_locallyFinite`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/ConjOpInvolutive.lean#L688) | special case | both models | not found in the base library by the checks | no |
| A4 | [`schur`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopReadAtOfBWitStatement.lean#L929) | special case | both models | not found in the base library by the checks; a model names `CategoryTheory.finrank_hom_simple_simple` in Mathlib as a more general fact (not certified) | yes |
| A4 | [`schur`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/DiscreteGroups/PiInvariants/CompactSupportTwists/TraceUnique.lean#L101) | special case | both models | not found in the base library by the checks | yes |
| A4 | [`schur_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/Divisibility/ProjLemmas.lean#L812) | special case | both models | not found in the base library by the checks; a model names `CategoryTheory.finrank_hom_simple_simple` in Mathlib as a more general fact (not certified) | yes |
| A5 | [`integral_conj_entry_mul_entry`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/IntegralConjInnerMulInnerOfIsEmptyEquiv.lean#L206) | special case | both models | not found in the base library by the checks | no |
| A5 | [`schur_orthogonality`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/UnfoldingSchurOrthogonalityDefiniteCoefficientsStatement.lean#L298) | special case | both models | not found in the base library by the checks | no |
| B2 | [`character_orthogonality_distinct`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/CuspidalDescent/GLDenseRanges/InertiaPartMaps/MapInj.lean#L553) | special case | both models | in the base library: follows in a few lines from `AddChar.sum_eq_zero_of_ne_one` (a proof compiled) | yes |
| B2 | [`chi_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/CuspidalDescent/GLDenseRanges/InertiaPartMaps/MapInj.lean#L433) | special case | both models | not found in the base library by the checks; a model names `AddChar.sum_eq_zero_of_ne_one` in Mathlib as a more general fact (not certified) | yes |
| B2 | [`orth_ne`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/PositivityTheory/AutomorphicForms/PublishedInputs/NonzeroTypes/Isotypic₂.lean#L58) | special case | both models | not found in the base library by the checks; a model names `AddChar.sum_eq_zero_of_ne_one` in Mathlib as a more general fact (not certified) | yes |
| B2 | [`orth_self`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/PositivityTheory/AutomorphicForms/PublishedInputs/NonzeroTypes/Isotypic₂.lean#L54) | special case | both models | in the base library: follows from its declarations in a few lines | yes |
| B2 | [`sum_mul_conj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/PairCheckThreeTwo.lean#L60) | special case | both models | not found in the base library by the checks; a model names `FDRep.char_orthonormal` in Mathlib as a more general fact (not certified) | no |
| B4 | [`freeOrbit_projector_eigen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/LevelMoveEigenlatticeSlopeDefinite.lean#L50) | special case | both models | not found in the base library by the checks | yes |
| E2 | [`exists_orth_decomp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HyperbolicPlaceProducts/SecondLevelArithmeticNorm.lean#L133) | special case | both models | not found in the base library by the checks; a model names `stdOrthonormalBasis` in Mathlib as a more general fact (not certified) | yes |
| R5 | [`simdiag`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/LaplaceOperators/LaplaceFoundations/StepIBase.lean#L570) | special case | read against the Lean statement | not found in the base library by the checks | yes |
| R5 | [`simultaneous_diagonalisation`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsSimultaneousDiagonalisationPosDefHermitian.lean#L74) | special case | read against the Lean statement | not found in the base library by the checks | no |

## Every fact on the list

### Point groups and representations

**A1:** Every finite subgroup of the 3-dimensional rotation group SO(3) is isomorphic to a cyclic group C_n, a dihedral group D_n, the tetrahedral group T, the octahedral group O, or the icosahedral group I.

Answer: no match found.

**A2:** Every finite-dimensional complex representation of a finite point group G is completely reducible into a direct sum of irreducible unitary representations.

Answer: a special case.

- [`semisimple_of_locallyFinite`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/ConjOpInvolutive.lean#L688) (a special case; judged by both models; not found in the base library by the checks): Let K be a compact topological group acting by linear maps on a complex vector space V, such that every vector lies in a finite-dimensional invariant subspace on which the action is continuous (in the weak sense for all linear functionals). Then the representation is semisimple, every minimal nonzero subrepresentation is finite-dimensional, and every subrepresentation is the sum of the minimal subrepresentations it contains.
- Lemmas that a proof could use (7): [`UpperTheory.exists_equivariant_projections_of_sum_irreducible`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/BuildingsResidueChars/ExistsEquivariantProjectionsOfSumIrreducible.lean#L54), [`exists_isCompl`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/FreeMonoidAlgebraOfCharacterVanishesOffOneStatement.lean#L111), [`exists_typeComplement`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/ConjOpInvolutive.lean#L277), [`isAdmissible_of_hasFiniteLength_lemma_5`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/AdmissibleOfFiniteLengthSubquotients.lean#L71) and 3 more. Descriptions are in the pack.

**A3:** If Gamma_1 and Gamma_2 are two inequivalent irreducible complex representations of a finite group G and a linear operator A satisfies A Gamma_1(g) = Gamma_2(g) A for all g in G, then A = 0.

Answer: a full statement.

- [`intertwining_eq_zero_of_isEmpty`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MvZOneEqMapUnivSubst.lean#L65) (a full statement; read against the Lean statement; in the base library: follows in a few lines from `Representation.IsIrreducible.instSubsingletonIntertwiningMapOfIsEmptyEquiv` (a proof compiled)): Let G be a group, and let V and A be complex vector spaces carrying irreducible representations ρ and α of G. If there are no isomorphisms between ρ and α, then every G-equivariant linear map from V to A is the zero map.
- Lemmas that a proof could use (4): [`eq_zero_of_equiv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/TemperedRepresentationTheory/BernsteinNarrowness/BernsteinClosure/RamifiedMultiplicityOne.lean#L558), [`exists_asAlgebraHom_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/EquivContra.lean#L93), [`intertwining_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CellFunctorNonscalarOffdiag.lean#L136), [`schur_vanish`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/RealFockThetaLiftVanishingOfGeneratingVectorsStatement.lean#L1082). Descriptions are in the pack.

**A4:** If Gamma is an irreducible complex representation of a finite group G and a linear operator A commutes with Gamma(g) for all g in G, then A is a scalar multiple of the identity operator.

Answer: a full statement.

- [`scalar_of_commute`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/AbConv.lean#L44) (a full statement; judged by both models; in the base library: follows in a few lines from `Representation.IsIrreducible.algebraMap_intertwiningMap_bijective_of_isAlgClosed` (a proof compiled)): Let V be a finite-dimensional complex vector space carrying an irreducible representation of a group G, and let f be a linear endomorphism of V that commutes with every operator in the representation. Then f is a scalar multiple of the identity, that is, there is a complex number c with f(v) = c·v for all v in V.
- [`schur_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/CharacterIdempotents/Scalar.lean#L54) (a full statement; judged by both models; not found in the base library by the checks; a model names `CategoryTheory.finrank_endomorphism_simple_eq_one` in Mathlib as a more general fact (not certified)): Let W be a simple finite-dimensional complex representation of a group G, and let T be a linear endomorphism of W that commutes with the action of every element of G. Then T is a scalar multiple of the identity map on W.
- [`schur`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopReadAtOfBWitStatement.lean#L929) (a special case; judged by both models; not found in the base library by the checks; a model names `CategoryTheory.finrank_hom_simple_simple` in Mathlib as a more general fact (not certified)): Let W be a nonzero finite-dimensional complex vector space, and let G be a set with a family of linear maps ρ(h) on W, one for each h in G, such that the only subspaces invariant under all ρ(h) are the zero subspace and W itself. If T is a linear map on W that commutes with every ρ(h), then T is a scalar multiple of the identity, that is, there is a complex number a with T(w) = a·w for all w in W.
- [`schur`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/DiscreteGroups/PiInvariants/CompactSupportTwists/TraceUnique.lean#L101) (a special case; judged by both models; not found in the base library by the checks): Let Y be a nontrivial complex vector space, and let S be a family of linear endomorphisms of Y that acts irreducibly, meaning the only subspaces invariant under all of S are the zero subspace and Y itself. If a linear endomorphism z of Y commutes with every element of S, then z is a scalar multiple of the identity, that is, there is a complex number μ with z(y) = μy for all y in Y.
- [`schur_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/Divisibility/ProjLemmas.lean#L812) (a special case; judged by both models; not found in the base library by the checks; a model names `CategoryTheory.finrank_hom_simple_simple` in Mathlib as a more general fact (not certified)): Let k be an algebraically closed field, G a group, and V a finite-dimensional k-vector space carrying an irreducible representation of G. If T is a linear endomorphism of V that commutes with the action of every group element, then T is a scalar multiple of the identity map on V.
- Lemmas that a proof could use (1): [`scalar_of_surj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PassIn3AtRealTStatement.lean#L503). Descriptions are in the pack.

**A5:** For inequivalent unitary irreps Gamma_i, Gamma_j: sum_g conj(Gamma_i(g)_{mu,nu}) Gamma_j(g)_{alpha,beta} = (|G|/l_i) delta_{ij} delta_{mu,alpha} delta_{nu,beta}, with the same irrep index meaning equivalent irreps taken as the same matrix representative.

Answer: a special case.

- [`integral_conj_entry_mul_entry`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/IntegralConjInnerMulInnerOfIsEmptyEquiv.lean#L206) (a special case; judged by both models; not found in the base library by the checks): Let ρ be an irreducible unitary representation of a compact group G on a finite-dimensional complex inner product space V, with G carrying a probability measure μ (the setting is from the statement's context). For any orthonormal basis b indexed by a finite type ι, and any indices i, j, i', j' in ι, the integral over G with respect to μ of the product of the conjugate of the (i, j) matrix entry of ρ(k) and the (i', j') matrix entry of ρ(k) equals 1 divided by the dimension of V if i = i' and j = j', and 0 otherwise.
- [`schur_orthogonality`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/UnfoldingSchurOrthogonalityDefiniteCoefficientsStatement.lean#L298) (a special case; judged by both models; not found in the base library by the checks): Let G be a group with a left-invariant measure ν, and let Ω be a measurable subgroup of measure 1, with W a finite-dimensional complex inner product space carrying a unitary representation ρ of G that is measurable in the group variable and irreducible when restricted to Ω. Then for vectors a, a', x, x' in W, the function g ↦ conj(⟨a, ρ(g⁻¹)x⟩) · ⟨a', ρ(g⁻¹)x'⟩ is integrable on Ω, and the dimension of W times its integral over Ω equals ⟨a', a⟩ · ⟨x, x'⟩.
- Lemmas that a proof could use (3): [`natCast_mul_sum_trace_conj_eq_mul_trace`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PassIn3AtRealTStatement.lean#L135), [`natCast_mul_sum_trace_inv_mul_trace_mul_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PassIn3AtRealTStatement.lean#L171), [`schur_orthogonality`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HeightProofs/SchurOrthogonalityIndefiniteUnitaryGroup.lean#L68). Descriptions are in the pack.

**A6:** For a finite point group G of order |G|, the dimensions l_i of its distinct irreducible complex representations satisfy sum_i l_i^2 = |G|.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`convA`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/Divisibility/ProjLemmas.lean#L822), [`isIrreducible_of_sum_char_mul_char_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/AbsIrrCharRealiseOfPrimitiveRootCard.lean#L572), [`natCast_mul_sum_trace_conj_eq_mul_trace`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PassIn3AtRealTStatement.lean#L135), [`natCast_mul_sum_trace_inv_mul_trace_mul_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PassIn3AtRealTStatement.lean#L171) and 1 more. Descriptions are in the pack.

### Character tables and products

**B1:** The number of distinct irreducible complex representations of a finite point group G equals the number of conjugacy classes of G.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`comm_of_class`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/CharacterIdempotents/Scalar.lean#L34), [`convA`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/Divisibility/ProjLemmas.lean#L822), [`isIrreducible_of_sum_char_mul_char_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/AbsIrrCharRealiseOfPrimitiveRootCard.lean#L572), [`nonempty_iso_of_character`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/CuspParamOfGreenParametrisation.lean#L99) and 1 more. Descriptions are in the pack.

**B2:** For irreducible characters chi_i and chi_j of a finite group G of order |G|, the character inner product satisfies sum_{g in G} conj(chi_i(g)) chi_j(g) = |G| delta_{i,j}.

Answer: a special case.

- [`character_orthogonality_distinct`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/CuspidalDescent/GLDenseRanges/InertiaPartMaps/MapInj.lean#L553) (a special case; judged by both models; in the base library: follows in a few lines from `AddChar.sum_eq_zero_of_ne_one` (a proof compiled)): Let Q be a finite group and let χ assign to each index in I a homomorphism from Q into the nonzero complex numbers, with distinct indices giving distinct homomorphisms. For any two distinct indices s and t, the sum over all elements x of Q of the complex number χ_s(x)^(-1) times χ_t(x) equals zero.
- [`chi_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/CuspidalDescent/GLDenseRanges/InertiaPartMaps/MapInj.lean#L433) (a special case; judged by both models; not found in the base library by the checks; a model names `AddChar.sum_eq_zero_of_ne_one` in Mathlib as a more general fact (not certified)): Let Q be a finite group, and let f and g be two distinct homomorphisms from Q into the multiplicative group of nonzero complex numbers. Then the sum over all elements x of Q of f(x) inverse times g(x) equals zero.
- [`orth_ne`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/PositivityTheory/AutomorphicForms/PublishedInputs/NonzeroTypes/Isotypic₂.lean#L58) (a special case; judged by both models; not found in the base library by the checks; a model names `AddChar.sum_eq_zero_of_ne_one` in Mathlib as a more general fact (not certified)): Let Γ be a finite group (with the sum running over all its elements) and let χ and χ' be two distinct homomorphisms from Γ to the multiplicative group of nonzero complex numbers. Then the sum over all g in Γ of the complex number χ(g)⁻¹ times χ'(g) equals zero.
- [`orth_self`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/PositivityTheory/AutomorphicForms/PublishedInputs/NonzeroTypes/Isotypic₂.lean#L54) (a special case; judged by both models; in the base library: follows from its declarations in a few lines): Let Γ be a finite group and χ a homomorphism from Γ to the multiplicative group of nonzero complex numbers. Then the sum over all elements g of Γ of the product of the inverse of χ(g) with χ(g) equals the number of elements of Γ, as a complex number.
- [`sum_mul_conj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/PairCheckThreeTwo.lean#L60) (a special case; judged by both models; not found in the base library by the checks; a model names `FDRep.char_orthonormal` in Mathlib as a more general fact (not certified)): Let G be a finite group and let χ and ψ be homomorphisms from G to the multiplicative group of nonzero complex numbers. The sum over all elements z of G of χ(z) times the complex conjugate of ψ(z) equals the order of G if χ and ψ are equal, and equals zero otherwise.
- Lemmas that a proof could use (3): [`character_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CentralIdempotentIrreducibleCharacterProps.lean#L15), [`eigen_data`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/IndefiniteReal/TraceOfDiag.lean#L34), [`sum_trace_mul_star_nat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TwistedVirtualCharacterNormOneSupportStatement.lean#L366). Descriptions are in the pack.

**B3:** For g,h in G: sum_i conj(chi_i(g)) chi_i(h) = |C_G(g)| (centralizer order) if g and h are conjugate, and 0 otherwise; |G|/|C(g)| is wrong.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`character_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CentralIdempotentIrreducibleCharacterProps.lean#L15), [`natCard_isConj_mul_natCard_centralizer`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/GlobalFields/TateThesis/Chebotarev.lean#L77). Descriptions are in the pack.

**B4:** For a unitary representation U of a finite group G on a Hilbert space and an irreducible character chi_i of dimension l_i, the operator P_i = (l_i / |G|) sum_{g in G} conj(chi_i(g)) U(g) is an orthogonal projection onto the subspace transforming according to the i-th irreducible representation.

Answer: a special case.

- [`freeOrbit_projector_eigen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/LevelMoveEigenlatticeSlopeDefinite.lean#L50) (a special case; judged by both models; not found in the base library by the checks): Let K be a field, V a K-vector space, G a finite group acting on a finite set C, and for each Z in C let e(Z) be a linear idempotent on V with pairwise products zero for distinct labels and summing to the identity, equivariant under a representation ρ of G on V, where G acts freely on C and χ is a one-dimensional character of G. Then there is a finite set O of orbit representatives of C such that every element of C lies in the G-orbit of some o in O, and for every χ-eigenvector F the projection of F is given by the twisted average over O and G, and the averaged vectors built from any family of e-fixed vectors are χ-eigenvectors whose e-components at translates of o are the corresponding twisted images.
- Lemmas that a proof could use (6): [`UpperTheory.exists_equivariant_projections_of_sum_irreducible`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/BuildingsResidueChars/ExistsEquivariantProjectionsOfSumIrreducible.lean#L54), [`comm_proj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/BlockEvaluation/CprsMulRight.lean#L51), [`kfin_starProj_comm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/DiscreteSeriesExistence/PropsKfin.lean#L53), [`proj_comm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/IntegrableConvolution/JointEx.lean#L23) and 2 more. Descriptions are in the pack.

**B5:** The character of the direct product representation Gamma_1 x Gamma_2 of a group G is the pointwise product of the characters: chi_{1 x 2}(g) = chi_1(g) chi_2(g) for all g in G.

Answer: no match found.

**B6:** For an irreducible complex representation Gamma of a finite group G with character chi, the Frobenius-Schur indicator (1/|G|) sum_{g in G} chi(g^2) equals 1 if Gamma is real, -1 if Gamma is pseudoreal, and 0 if Gamma is complex.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`natCast_mul_sum_trace_conj_eq_mul_trace`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PassIn3AtRealTStatement.lean#L135), [`sum_character_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/IntegralMulRightOfCompact.lean#L86). Descriptions are in the pack.

### Symmetry and selection rules

**C1:** Any bijective transformation on the space of pure quantum states (rays in a Hilbert space) that preserves transition probabilities |<psi|phi>|^2 is induced by either a unitary linear operator or an antiunitary antilinear operator, unique up to a phase factor.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`mem_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/AdmissibleSmoothVectors/FinOfPI.lean#L36), [`twist_smul_mem_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/HighestWeights/ModelTwist.lean#L60), [`unitary_of_map`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/SymmetricPowerTransfer/GlobalUnitaryForms/ScalarTuples/AdmissibleTraceRegular.lean#L631), [`vec_law`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsLinearSection.lean#L54). Descriptions are in the pack.

**C2:** If H commutes with U(G), each eigenspace is invariant under U(G) and decomposes into irreps of G; degeneracy is a sum of irrep dimensions (at least one irrep dimension), and is exactly that generically.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The term 'generically' is never defined, so the claim that the degeneracy equals a single irrep dimension cannot be checked; it needs to mean 'no accidental degeneracy, and no extra symmetry such as an antiunitary one beyond G'. The statement also leaves implicit that U is a unitary representation, and that the eigenspace is finite-dimensional so that it decomposes into finitely many irreps. A precise statement, proposed by a model: Let U be a unitary representation of a group G on the Hilbert space, and let H commute with every U(g). Then each finite-dimensional eigenspace of H is invariant under U(G) and is a direct sum of irreducible representations of G, so its degeneracy is a sum of irrep dimensions and is at least the dimension of one irrep. If there is no accidental degeneracy (no additional symmetry, and no fine-tuned parameters), the eigenspace carries a single irrep and its degeneracy equals that irrep's dimension. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (6): [`UpperTheory.exists_equivariant_projections_of_sum_irreducible`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/BuildingsResidueChars/ExistsEquivariantProjectionsOfSumIrreducible.lean#L54), [`eig_abs`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/CrystallineBaseChange/LieX0EqRaisingLowering.lean#L64), [`exists_eigen_of_mem_iSup`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsLocalComponentEigenvectorSplitPlace.lean#L28), [`isSemisimpleRepresentation_of_norm_map`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/IntegralConjInnerMulInnerOfIsEmptyEquiv.lean#L250) and 2 more. Descriptions are in the pack.

**C3:** If psi_i, O, and psi_j transform under irreducible representations Gamma_i, Gamma_O, and Gamma_j of a point group G, respectively, then the matrix element <psi_i | O | psi_j> is zero unless the triple tensor product conj(Gamma_i) x Gamma_O x Gamma_j contains the totally symmetric representation.

Answer: no match found.

**C4:** By the Wigner-Eckart theorem, <i,mu|T_k|j,nu> = sum over CG coefficients times a reduced matrix element independent of mu, k, nu (one per multiplicity of Gamma_i in Gamma_O x Gamma_j).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The content is the standard Wigner–Eckart theorem for a finite or compact group, but the statement never says that the T_k are the components of an irreducible tensor operator transforming as the irrep Γ_O. It also leaves Γ_O, the basis functions |i,μ⟩, and the sum over the multiplicity index undefined, so as written it cannot be checked. A precise statement, proposed by a model: Let G be a finite (or compact) group acting unitarily, and let T^O_k (k=1..d_O) be an irreducible tensor operator, i.e. g T^O_k g^{-1} = Σ_{k'} D^O_{k'k}(g) T^O_{k'}. Let |i,μ⟩ and |j,ν⟩ be orthonormal partner functions of irreps Γ_i and Γ_j. Then ⟨i,μ|T^O_k|j,ν⟩ = Σ_{α=1}^{n} ⟨i μ, α | O k; j ν⟩* ⟨i‖T^O‖j⟩_α, where the ⟨i μ, α | O k; j ν⟩ are Clebsch–Gordan (coupling) coefficients, n is the multiplicity of Γ_i in Γ_O⊗Γ_j, and the reduced matrix elements ⟨i‖T^O‖j⟩_α are independent of μ, k and ν. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`commutant_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CommutantScalar.lean#L161), [`inner_intertwiners`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/IsotypicOrthogonalDecomposition.lean#L172), [`integral_conj_entry_mul_entry`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/IntegralConjInnerMulInnerOfIsEmptyEquiv.lean#L206). Descriptions are in the pack.

**C5:** Jahn-Teller theorem: a nonlinear molecule in an orbitally degenerate electronic state (apart from Kramers degeneracy) is unstable against some non-totally-symmetric nuclear distortion that lifts the degeneracy.

Answer: no match found.

**C6:** For a representation Gamma of a group G with character chi, the characters of the symmetric square and antisymmetric square representations are chi_+(g) = (1/2)(chi(g)^2 + chi(g^2)) and chi_-(g) = (1/2)(chi(g)^2 - chi(g^2)).

Answer: no match found.

### Variational principles

**D1:** For H self-adjoint bounded below with ground energy E_0, <psi|H|psi>/<psi|psi> >= E_0 for nonzero psi in the form domain, with equality iff psi is a ground-state eigenvector.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`re_inner_apply_le_of_eigen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/HoweFiniteLengthUniqueMaximalOfCyclic.lean#L504), [`re_inner_le_of_isSymmetric_eigen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/BochnerInequality/KUnitB.lean#L64). Descriptions are in the pack.

**D2:** For H bounded below with eigenvalues E_k below the essential spectrum, and H_n the compression of H (P H P) to an n-dimensional subspace, the eigenvalues satisfy E_k <= e_k (Hylleraas-Undheim-MacDonald).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines e_k. It also does not say that both E_k and e_k are in increasing order counted with multiplicity, or that the trial subspace must lie in the (form) domain of H. Under those readings the bound E_k <= e_k for k = 1..n follows from the min-max principle. A precise statement, proposed by a model: Let H be self-adjoint and bounded below, with eigenvalues E_1 <= E_2 <= ... below its essential spectrum, counted with multiplicity. Let V be an n-dimensional subspace of the form domain of H, with orthogonal projection P, and let e_1 <= ... <= e_n be the eigenvalues of PHP restricted to V. Then E_k <= e_k for every k <= n for which E_k exists; Hylleraas-Undheim-MacDonald adds that the e_k interlace and decrease as V is enlarged. Not yet confirmed by a person of the field.

**D3:** If a family of self-adjoint Hamiltonians H(lambda) depends smoothly on a real parameter lambda and psi(lambda) is a normalized eigenvector with nondegenerate eigenvalue E(lambda), then dE(lambda)/d(lambda) = <psi(lambda) | dH(lambda)/d(lambda) | psi(lambda)>.

Answer: no match found.

**D4:** Brillouin's theorem: <Phi_0|H|Phi_a^r> = 0 when Phi_0 is a Hartree-Fock determinant (satisfying the Fock equations), not for arbitrary determinants.

Answer: no match found.

### Many-electron wavefunctions

**E1:** For a normalized N-electron Slater determinant |Phi> built from orthonormal spin-orbitals {phi_i} and a Hamiltonian H = sum_i h(i) + sum_{i<j} v(i,j) of one- and two-electron operators, the expectation value <Phi | H | Phi> equals sum_i <phi_i | h | phi_i> + sum_{i<j} (<phi_i phi_j | v | phi_i phi_j> - <phi_i phi_j | v | phi_j phi_i>).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`norm_det_gram_of_decomp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HyperbolicPlaceProducts/SecondLevelArithmeticNorm.lean#L153). Descriptions are in the pack.

**E2:** Given a finite set of linearly independent vectors {v_i} with positive-definite overlap matrix S_{ij} = <v_i | v_j>, the transformed vectors w_j = sum_i (S^{-1/2})_{ij} v_i are orthonormal and minimize sum_i ||w_i - v_i||^2 among all orthonormal bases spanning the same subspace.

Answer: a special case.

- [`exists_orth_decomp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HyperbolicPlaceProducts/SecondLevelArithmeticNorm.lean#L133) (a special case; judged by both models; not found in the base library by the checks; a model names `stdOrthonormalBasis` in Mathlib as a more general fact (not certified)): Let V be a complex inner product space and let u_1, ..., u_m be linearly independent vectors in V. Then there exist an orthonormal family e_1, ..., e_m in V and a complex m-by-m matrix A such that each u_i equals the sum over k of A_{ik} e_k.
- Lemmas that a proof could use (6): [`core_gram`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/LieMetricHeightBound.lean#L173), [`core_gram_posDef`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/SemiabelianLieMetricHeight.lean#L649), [`exists_orthogonal_coefficients`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/IsotropicQuotientStructure.lean#L132), [`exists_orthonormal_of_linearIndependent`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsOrthonormalOfLinearIndependent.lean#L90) and 2 more. Descriptions are in the pack.

**E3:** For a system of interacting electrons in an external potential v(r) with a nondegenerate ground state, the ground-state electron density rho(r) uniquely determines the external potential v(r) up to an additive constant.

Answer: no match found.

### Great orthogonality consequences

**R1:** The reduction formula: the multiplicity of irrep i in a representation with character chi is (1/|G|) sum_g conj(chi_i(g)) chi(g).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`character_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CentralIdempotentIrreducibleCharacterProps.lean#L15), [`isIrreducible_of_norm_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CentralIdempotentsSimpleFDRepFiniteFinsumEqOne.lean#L71), [`natCast_mul_sum_trace_conj_eq_mul_trace`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PassIn3AtRealTStatement.lean#L135), [`schur_orthogonality`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/UnfoldingSchurOrthogonalityDefiniteCoefficientsStatement.lean#L298) and 2 more. Descriptions are in the pack.

### Wigner theorem time reversal

**R2:** Time reversal is antiunitary; Kramers degeneracy holds for odd electron number, and Frobenius-Schur indicators predict extra degeneracy.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement bundles three separate facts and leaves out the hypothesis that the Hamiltonian commutes with time reversal. Without that hypothesis Kramers degeneracy fails: one electron in a magnetic field, H = μB σ_z, has nondegenerate levels. The Frobenius–Schur clause is too vague to check, because it does not say which indicator values give extra degeneracy, and the answer depends on whether T² = +1 or T² = −1. A precise statement, proposed by a model: The time-reversal operator T is antiunitary. If the Hamiltonian commutes with T and the system has an odd number of electrons (so T² = −1), every energy level is at least doubly degenerate (Kramers). More generally, for a T-invariant Hamiltonian with symmetry group G and an irreducible representation of Frobenius–Schur indicator ε ∈ {1, 0, −1}, time reversal forces a doubling of the degeneracy exactly when ε ≠ 1 for T² = +1, and exactly when ε ≠ −1 for T² = −1 (Wigner–Herring test). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`UpperTheory.V.AlgebraTools.Det.signLemma`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CurveDVRSpecialization/SeedOf.lean#L50), [`isIrreducible_of_sum_char_mul_char_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/AbsIrrCharRealiseOfPrimitiveRootCard.lean#L572), [`schur_sesq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/JointHarmonicsLowestKTypeCoefficientReal.lean#L831). Descriptions are in the pack.

### Hellmann-feynman forces

**R3:** For exact or variational wavefunctions fully optimized in a basis-independent parameter, dE/dR = <psi|dH/dR|psi>.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the Hellmann–Feynman theorem, but the condition 'fully optimized in a basis-independent parameter' is garbled and does not clearly state that the basis functions must not depend on R. If they do, as with atom-centred Gaussians, Pulay terms appear. The statement also omits that psi must be normalized, and it leaves undefined what R and E are. A precise statement, proposed by a model: Let H(R) depend smoothly on a parameter R, and let psi(R) be a normalized eigenfunction of H(R) with eigenvalue E(R). Alternatively, let psi(R) be a normalized variational wavefunction made stationary with respect to all its variational parameters, in a basis or functional form that does not itself depend on R. Then dE/dR = <psi|dH/dR|psi>. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`hasDeriv_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJAPRRest.lean#L838), [`inner_deriv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/LaplaceOperators/KTypeLemma/EqZeroOfCoef.lean#L77), [`sdd_quad_eig`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/SemiAll.lean#L662), [`star_dotProduct_mulVec_of_isHermitian`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/FiniteCovolume/Assembly.lean#L351). Descriptions are in the pack.

### Hohenberg-kohn variational

**R4:** E[rho] >= E_0 for all N-representable densities, with equality at the ground-state density.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines E[rho] or E_0: it does not say which energy functional is meant or which external potential v and electron number N it refers to. Hohenberg and Kohn 1964 defined the functional only on v-representable densities, so the claim for all N-representable densities needs the Levy–Lieb constrained-search functional, which must be stated. A precise statement, proposed by a model: For N electrons in an external potential v, define E_v[rho] = F[rho] + ∫ v(r) rho(r) dr, where F[rho] = min over antisymmetric N-electron Psi giving density rho of <Psi|T + V_ee|Psi> (Levy–Lieb constrained search). Then E_v[rho] >= E_0 for every N-representable density rho, where E_0 is the ground-state energy of H = T + V_ee + sum_i v(r_i). Equality holds when rho is a ground-state density of H. Not yet confirmed by a person of the field.

### Roothaan secular equation

**R5:** Within a finite basis, the variational problem becomes the generalized eigenproblem HC = SCE, with S the overlap matrix.

Answer: a special case.

- [`simdiag`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/LaplaceOperators/LaplaceFoundations/StepIBase.lean#L570) (a special case; read against the Lean statement; not found in the base library by the checks): Let A be a positive definite real d-by-d matrix and C a symmetric real d-by-d matrix. Then there exist an invertible real matrix P and a real vector c of length d such that PᵀAP is the identity matrix and PᵀCP is the diagonal matrix with entries c.
- [`simultaneous_diagonalisation`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsSimultaneousDiagonalisationPosDefHermitian.lean#L74) (a special case; read against the Lean statement; not found in the base library by the checks): Let ι be any finite index set, and let G and G' be complex ι-by-ι matrices, where G is positive definite and G' is Hermitian. Then there exist an invertible complex matrix T and real numbers d_i (indexed by ι) such that the conjugate transpose of T times G times T is the identity matrix, and the conjugate transpose of T times G' times T is the diagonal matrix with entries d_i.
- Lemmas that a proof could use (1): [`eq_eigenvectors_mul_diagonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HeightKernels/AssemblyAnalytic.lean#L855). Descriptions are in the pack.
