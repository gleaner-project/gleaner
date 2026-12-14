# What the proof holds for crystallography and solid-state physics

**In short:** Of the 29 facts on this list, the proof holds a full statement for 0 and a special case for 3. For 20 it holds only general lemmas, and for 6 no match was found. On its route, the proof relies on 3 published results that the field uses itself and 0 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 3 | 11 |
| only a lemma that a proof of it could use | 20 | 17 |
| no match found | 6 | 1 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Lattices and space groups | 7 | 0 | 0 | 6 | 1 |
| Reciprocal lattices | 5 | 0 | 1 | 3 | 1 |
| Diffraction and fourier analysis | 6 | 0 | 2 | 2 | 2 |
| Band theory | 6 | 0 | 0 | 4 | 2 |
| Space group classification | 1 | 0 | 0 | 1 | 0 |
| Representation of space groups | 1 | 0 | 0 | 1 | 0 |
| Structure factor definition | 1 | 0 | 0 | 1 | 0 |
| Periodic operators spectrum | 1 | 0 | 0 | 1 | 0 |
| Topological band invariants | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/crystallography.needs.json` and `packs/crystallography.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+crystallography%3A+); the form asks for the same three things.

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

- **A definition:** [dual](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/HermitianLattices/StatementLat.lean#L31) [definition that the proof introduces]. The reciprocal lattice of a crystal is exactly the dual lattice with respect to the inner product; it is used in diffraction and Brillouin-zone analysis. In the proof: a definition of the proof that 5,489 declarations need; its statement needs 1 definitions of the proof.
- **A definition:** [GLint](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SatakeDualWeyl/Statement.lean#L197) [definition that the proof introduces]. GL_3(Z) as integer matrices invertible over Z gives lattice basis changes and arithmetic crystal classes. In the proof: a definition of the proof that 2,060 declarations need; its statement needs 1 definitions of the proof.
- **A definition:** [fixed](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/Definitions/Foundations/SmoothPartStable.lean#L19) [definition that the proof introduces]. Neumann's principle: the allowed physical property tensors of a crystal are the vectors fixed by its point group acting on tensor space. In the proof: a definition of the proof that 1,314 declarations need; its statement needs 1 definitions of the proof.

One of the two models named 12 more; they are in `packs/crystallography.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| B1 | [`UpperTheory.V.AlgebraTools.almost_selfdual_dual_full`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/TwoBlock.lean#L350) | special case | both models | not found in the base library by the checks | yes |
| B1 | [`UpperTheory.V.AlgebraTools.dual_lattice`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/DualLattice.lean#L65) | special case | both models | not found in the base library by the checks | no |
| B1 | [`dual_dual_of_isLattice`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ApplyWordMemDualWeyl.lean#L186) | special case | both models | not found in the base library by the checks; a model names `LinearMap.BilinForm.dualSubmodule_dualSubmodule_of_basis` in Mathlib as a more general fact (not certified) | yes |
| B1 | [`exists_equiv_innerDual`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/LatticeFourierOfContDiffFiniteDimensional.lean#L182) | special case | both models | not found in the base library by the checks | yes |
| C3 | [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L80) | special case | a stronger model, against the Lean statement | not found in the base library by the checks; a model names `Real.tsum_eq_tsum_fourier` in Mathlib as a special case of it (not certified) | no |
| C3 | [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | no |
| C4 | [`hasSum_norm_sq_of_summable`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/LintegralLintegralNormSqRiemannTheta.lean#L101) | special case | both models | not found in the base library by the checks | no |
| C4 | [`integral_norm_sq_expSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SumIntervalIntegralLeOfSpaced.lean#L83) | special case | both models | not found in the base library by the checks; a model names `AddCircle.hasSum_sq_fourierCoeff` in Mathlib as a more general fact (not certified) | no |
| C4 | [`tof_torus_parseval`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SquareIntegrability/TofTorMkCIsQuotientMap.lean#L233) | special case | both models | not found in the base library by the checks | no |

## Every fact on the list

### Lattices and space groups

**A1:** Crystallographic restriction theorem: If an orthogonal transformation of R^2 or R^3 preserves a lattice of full rank, then any finite-order rotation in its point group has order 1, 2, 3, 4, or 6.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`orthogonal_cases`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/ArchimedeanWhittaker/FiltrationCocycleLiftCriterion.lean#L135). Descriptions are in the pack.

**A2:** Bieberbach's first theorem: Every crystallographic group in R^n (a discrete cocompact subgroup of the Euclidean group E(n)) contains a normal subgroup of finite index that is a free abelian group of rank n consisting of pure translations.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`free_finite_finrank_of_discrete_span`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ModuliProofs/UnimodularSymplecticCoordinatesAndLatticeRank.lean#L68), [`free_finite_finrank_of_lattice_embedding`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaShiftProofs/ExistsEqCexpQuadraticOfEquivalentFactors.lean#L99). Descriptions are in the pack.

**A3:** Two crystallographic groups in R^n are isomorphic as abstract groups iff they are conjugate in the affine group Aff(n) (by an affine bijection).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`exists_conj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/ConstituentConditionAtDistinguishedPrime.lean#L122), [`exists_equiv_of_lattices`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/HasMarkingTransportOfCmTypeEmbedding.lean#L25), [`exists_real_equiv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/CountablePointsOfOnto.lean#L43), [`mem_conj_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalConditionsOfEquiv.lean#L94). Descriptions are in the pack.

**A4:** For each n there are finitely many crystallographic groups up to isomorphism (affine equivalence); there are 17 in R^2 and 219 in R^3 up to affine equivalence (230 if orientation-preserving equivalence is used).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_finite_classes`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsFiniteRepresentatives.lean#L106), [`exists_lattice_reps`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/SphericalCoordinates/PTorusCount.lean#L29). Descriptions are in the pack.

**A5:** In R^3 there are exactly 14 Bravais lattice types (Bravais flock classes), grouped into 7 crystal systems (lattice systems).

Answer: no match found.

**A6:** Law of rational indices: Every plane in R^3 that contains three non-collinear points of a given lattice has an equation h*x + k*y + l*z = c in lattice basis coordinates where the Miller indices h, k, l can be chosen to be coprime integers.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`LinesLatticeBasis.proof`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HeightKernels/PLinesLatticeBasis.lean#L11), [`exists_int_of_mem_span`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HeightKernels/ThetaGauss.lean#L109), [`gtD_lat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/Transference.lean#L79). Descriptions are in the pack.

**A7:** Wigner-Seitz cell tiling: For any lattice L in R^n, the Wigner-Seitz cell (the set of points closer to the origin than to any other lattice point) is a convex polytope whose translates by L tile R^n with disjoint interiors.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The cell is defined with strict inequality, so it is an open set: it is not a (closed) polytope, and its translates miss the boundary points and do not cover R^n. The claim also needs L to have full rank n. Conway and Sloane allow lower-rank lattices, and for those the Voronoi cell in R^n is an unbounded prism, not a polytope. A precise statement, proposed by a model: Let L be a full-rank lattice in R^n. Its Wigner–Seitz (Voronoi) cell V = {x : |x| ≤ |x − v| for all v in L} is a bounded convex polytope, and its translates V + v (v in L) cover R^n and have pairwise disjoint interiors. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`HasCov.existsUnique_lattice_translate_mem_fundamentalDomain`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurePreservingOfBall.lean#L91), [`cover_round`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/ProjectiveLattices/ArchimedeanQuadraticData/D6P4Statement.lean#L94), [`exists_radius_lattice_translate_norm_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsSmoothCompactSupportHasSumLatticeTranslate.lean#L17). Descriptions are in the pack.

### Reciprocal lattices

**B1:** Duality of reciprocal lattices: If L is a lattice in R^n with basis a_1, ..., a_n, then the reciprocal lattice L* = {k in R^n : k . r in 2*pi*Z for all r in L} is a lattice of full rank with dual basis b_1, ..., b_n satisfying a_i . b_j = 2*pi*delta_{ij}, and (L*)* = L.

Answer: a special case.

- [`UpperTheory.V.AlgebraTools.almost_selfdual_dual_full`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/TwoBlock.lean#L350) (a special case; judged by both models; not found in the base library by the checks): Let A be a discrete valuation ring with fraction field F, and let V be a finite-dimensional F-vector space with a nondegenerate bilinear form. If Y is a full A-lattice in V, then the dual of Y with respect to that form, a submodule of V, is also a full lattice in V.
- [`UpperTheory.V.AlgebraTools.dual_lattice`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/DualLattice.lean#L65) (a special case; judged by both models; not found in the base library by the checks): Let A be a discrete valuation domain with fraction field F, and let V be a finite-dimensional F-vector space with a nondegenerate symmetric bilinear form B. For any full A-lattice Y in V, the dual lattice of Y with respect to B is again a full lattice, taking the dual twice returns Y, and every lattice Z in V satisfies m^s Z contained in Y for some natural number s, where m is the maximal ideal of A.
- [`dual_dual_of_isLattice`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ApplyWordMemDualWeyl.lean#L186) (a special case; judged by both models; not found in the base library by the checks; a model names `LinearMap.BilinForm.dualSubmodule_dualSubmodule_of_basis` in Mathlib as a more general fact (not certified)): Let V be a vector space over the rationals, and let B be a nondegenerate symmetric bilinear form on V. If M is a full lattice in V (a subgroup of V spanning V over the rationals), then taking the dual of the dual of M with respect to B gives back M itself.
- [`exists_equiv_innerDual`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/LatticeFourierOfContDiffFiniteDimensional.lean#L182) (a special case; judged by both models; not found in the base library by the checks): Let L be a lattice in a real inner product space E, with a finite index set ι and a ℤ-basis b of L. There exists a real basis b' of E indexed by ι whose ℤ-span is the dual lattice of L, together with a ℤ-linear equivalence φ from integer vectors indexed by ι onto the dual lattice, such that each φ(n) pairs with the real vector obtained from x via the basis of L as the sum of n_i x_i.
- Lemmas that a proof could use (4): [`csCovol_sq_eq_det_gram`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SatakeDualWeyl/KpqSubgroupCompact.lean#L150), [`exists_basis_span_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LatticeTheta/ThetaShiftInversion.lean#L168), [`exists_dual`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/TorusUniformisation/ChowMahlerFamilies/XFlagframeDual.lean#L48), [`isLattice_of_eq_span`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LatticeTheta/ThetaShiftInversion.lean#L176). Descriptions are in the pack.

**B2:** Volume of the reciprocal unit cell: For any lattice L in R^n with primitive cell volume V, the primitive cell of the reciprocal lattice L* (in the 2*pi convention) has volume (2*pi)^n / V.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`abs_det_mul_covolume_eq_nat_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/UnipotentRadicalIntegralPointsCovolume.lean#L1328), [`det_dual`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/AlgebraProofs/DualLatticeDegreeNeg.lean#L56), [`volume_fund`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/MetricDataUnique.lean#L41), [`volume_fundamentalDomain_periodLattice`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/KeyInNormalFormAndArchimedeanConstant.lean#L210) and 1 more. Descriptions are in the pack.

**B3:** For coprime (h,k,l), the spacing between adjacent planes of the family is d = 2*pi/|G_hkl|.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines G_hkl or says which axes the Miller indices refer to. The formula holds only when G_hkl = h b1 + k b2 + l b3, with the b_i the primitive reciprocal vectors (a_i·b_j = 2π δ_ij) of the primitive lattice vectors a_i. If the indices are taken on conventional non-primitive axes, as Kittel often does for cubic crystals, the formula fails: for fcc (100), the true lattice-plane spacing is a/2, while 2π/|G| gives a. A precise statement, proposed by a model: Let a1, a2, a3 be primitive vectors of a Bravais lattice and b1, b2, b3 the reciprocal primitive vectors with a_i·b_j = 2π δ_ij. For coprime integers (h,k,l), G_hkl = h b1 + k b2 + l b3 is normal to a family of lattice planes, and the spacing between adjacent planes of that family is d = 2π/|G_hkl|. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`gtD_lat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/HeightTheory/Transference.lean#L79). Descriptions are in the pack.

**B5:** Elastic scattering with incident k_0 occurs iff some reciprocal lattice vector G satisfies |k_0+G|=|k_0|, i.e. the sphere through the origin centered at -k_0 passes through G; G=0 is the trivial case.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The condition |k_0+G|=|k_0| is the Laue/Ewald condition for a diffraction peak. It is necessary but not sufficient for actual scattered intensity in a crystal with a basis, where the structure factor S_G can vanish (e.g. diamond (222)). Also, the 'iff' over 'some G' including G=0 is vacuous as written, so the statement should require a nonzero G for a Bragg reflection. A precise statement, proposed by a model: For a crystal with Bravais lattice L and reciprocal lattice L*, a Bragg (elastic) diffraction peak with scattered wavevector k' = k_0 + G can occur only if some nonzero G in L* satisfies |k_0+G| = |k_0|, i.e. G lies on the Ewald sphere of radius |k_0| centered at -k_0, which passes through the origin. The peak actually has nonzero intensity iff in addition the structure factor S_G is nonzero; for a monatomic Bravais lattice S_G is nonzero for every G. Not yet confirmed by a person of the field.

**B6:** The first Brillouin zone is the Wigner-Seitz cell of L*, with volume (2*pi)^n/V, and tiles reciprocal space under L* translations; each n-th zone also has this volume.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The mathematics is right, but the symbols L*, L and V are never defined, and n is used both for the dimension (in (2*pi)^n) and for the zone index ('each n-th zone'). As written, the volume formula cannot be checked against a stated setup. A precise statement, proposed by a model: Let L be a Bravais lattice in R^d whose primitive cell has volume V, and let L* = {G : e^{iG·R} = 1 for all R in L} be its reciprocal lattice. The first Brillouin zone is the Wigner-Seitz cell of L* about 0; it has volume (2*pi)^d/V, and its L*-translates tile R^d with overlaps only on boundaries. For every m >= 1, the m-th Brillouin zone also has volume (2*pi)^d/V and is a fundamental domain for L* up to sets of measure zero. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`HasCov.existsUnique_lattice_translate_mem_fundamentalDomain`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/MeasurePreservingOfBall.lean#L91), [`tile_average`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SquareIntegrability/TiledBoundaries/TileIntegral.lean#L207), [`volume_fund`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/MetricDataUnique.lean#L41), [`volume_fundamentalDomain_periodLattice`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/KeyInNormalFormAndArchimedeanConstant.lean#L210). Descriptions are in the pack.

### Diffraction and fourier analysis

**C1:** Bragg's law: For a family of parallel lattice planes with interplanar spacing d and a monochromatic wave of wavelength lambda incident at grazing angle theta, constructive interference occurs if and only if 2 * d * sin(theta) = n * lambda for some positive integer n.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says which outgoing direction it refers to. Bragg's law gives the constructive-interference condition only for waves reflected specularly from the given planes (angle of reflection equal to the grazing angle θ), and only in the kinematic picture that treats each plane as a partial mirror and ignores refraction. Without that, "constructive interference occurs if and only if" is not well defined. A precise statement, proposed by a model: For a monochromatic wave of wavelength λ incident at grazing angle θ on a family of parallel lattice planes with interplanar spacing d, the waves specularly reflected from successive planes (outgoing grazing angle also θ) interfere constructively if and only if 2d sin θ = nλ for some positive integer n. This is the kinematic approximation, with λ the wavelength in the crystal. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exists_int_sub_eq_mul_of_exp_neg_two_pi_I_div_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ComplexPointsClassifyMarkedPeriodsStatement.lean#L218). Descriptions are in the pack.

**C2:** Friedel's law: If the scattering density rho(r) of a crystal is real-valued, then the structure factor F(G) = integral over the unit cell of rho(r) * exp(-i * G . r) dr satisfies F(-G) = conjugate(F(G)), and hence the diffraction intensities satisfy |F(-G)|^2 = |F(G)|^2.

Answer: no match found.

**C3:** Poisson summation formula on lattices: For any Schwartz function f on R^n and any lattice L in R^n with primitive cell volume V, the sum of f over L equals (1/V) times the sum of the Fourier transform of f over the reciprocal lattice L*.

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The identity is true only when the Fourier transform normalization and the reciprocal-lattice convention are compatible, and the statement fixes neither. For example, Stein–Weiss's transform with e^{-2πi x·ξ} combined with the crystallographic reciprocal lattice a_i·b_j = 2πδ_ij gives a wrong formula, and a unitary (2π)^{-n/2} normalization changes the prefactor away from 1/V. A precise statement, proposed by a model: Let f be a Schwartz function on R^n, L a lattice with primitive cell volume V = vol(R^n/L), \\hat f(ξ) = ∫ f(x) e^{-2πi x·ξ} dx, and L* = {y : x·y ∈ Z for all x ∈ L}. Then Σ_{x∈L} f(x) = (1/V) Σ_{y∈L*} \\hat f(y). Equivalently, with \\hat f(k) = ∫ f(x) e^{-ik·x} dx and L* = {k : k·x ∈ 2πZ for all x ∈ L}, the same identity holds. Not yet confirmed by a person of the field.

- [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L80) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks; a model names `Real.tsum_eq_tsum_fourier` in Mathlib as a special case of it (not certified)): Let G be a locally compact, second countable, Hausdorff topological abelian group with Haar measure μ, let Γ be a discrete subgroup with fundamental domain 𝓕 of measure 1, and let B be a pairing of G with itself, continuous in its first argument, symmetric, multiplicative in the first argument, of modulus one, whose characters vanishing on Γ are exactly the elements of Γ, and which separates points. Let f be a continuous, compactly supported function from G to the complex numbers such that the sum over Γ of the absolute values of the integrals of f(x) B(x, γ) against μ is finite. Then the sum over Γ of f(ξ) equals the sum over γ in Γ of the integral of f(x) B(x, γ) with respect to μ (Poisson summation).
- [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let f be a continuous complex-valued function on real n-space whose translates by integer lattice points are uniformly dominated on bounded sets by a summable family, and let F be its Fourier transform, assumed to satisfy the summability condition that the sum of the absolute values of F over the integer lattice converges. Then for every real vector u, the sum of f over the translates by lattice points of u equals the sum over lattice points n of exp(2πi n·u) times F(n), which is the Poisson summation formula.
- Lemmas that a proof could use (4): [`comb_of_basis`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MembershipProofs/AdelicCharacterRationalDual.lean#L54), [`integral_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FourierTransformMatrixSpaceInvolution.lean#L75), [`schwartz_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanCompactSetDensityBoundedStatement.lean#L105), [`setIntegral_cube`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/GlobalFields/TateThesis/LatticePoisson.lean#L197). Descriptions are in the pack.

**C4:** A function in L^2(R^n/L) has Fourier series sum over G in L* of c_G exp(iG.r), with (1/V)∫|f|^2 over the cell = sum |c_G|^2, so the cell norm squared is V·sum|c_G|^2.

Answer: a special case.

- [`hasSum_norm_sq_of_summable`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/LintegralLintegralNormSqRiemannTheta.lean#L101) (a special case; judged by both models; not found in the base library by the checks): Let g be a natural number and let c assign a complex number to each integer vector in Z^g, with the sum of the absolute values of the c(m) finite. Then the sum over all m in Z^g of |c(m)|^2 equals the integral over the unit cube [0,1]^g of the squared modulus of the Fourier series sum over m of c(m) e^{2 pi i m·x}.
- [`integral_norm_sq_expSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SumIntervalIntegralLeOfSpaced.lean#L83) (a special case; judged by both models; not found in the base library by the checks; a model names `AddCircle.hasSum_sq_fourierCoeff` in Mathlib as a more general fact (not certified)): Let s be a finite set of natural numbers and let b assign a complex number to each natural number. For any real number y, the integral over the interval from y to y+1 of the squared modulus of the sum over n in s of b(n) times exp(2πi n t) equals the sum over n in s of the squared modulus of b(n).
- [`tof_torus_parseval`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SquareIntegrability/TofTorMkCIsQuotientMap.lean#L233) (a special case; judged by both models; not found in the base library by the checks): Let F be a continuous complex-valued function on d-dimensional real space that is periodic with period 1 in each coordinate. Then the squared norms of its Fourier coefficients over the unit cube, indexed by integer vectors n, sum to the integral of the squared norm of F over the unit cube (Parseval's identity for the torus).
- Lemmas that a proof could use (2): [`integral_eq_tsum_fd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/GlobalProofs/IntegralEqTsumFd.lean#L116), [`plancherel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/IntegralNormSqLp.lean#L51). Descriptions are in the pack.

**C5:** Convolution theorem for structure factors: The Fourier transform of the convolution of a lattice Dirac comb sum_{R in L} delta(r - R) with a unit-cell basis density rho_0(r) is the product of the reciprocal lattice Dirac comb ((2*pi)^n / V) * sum_{G in L*} delta(k - G) and the structure factor F(k).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never ties F(k) to rho_0: it does not say F(k) = ∫ rho_0(r) e^{-i k·r} d^n r. It also leaves n, V and the Fourier convention unspecified, and the prefactor (2π)^n/V holds only for the convention ∫ f(r) e^{-ik·r} dr with no normalising factor. A precise statement, proposed by a model: Let L be a lattice in R^n whose unit cell has volume V, with reciprocal lattice L* = {G : e^{iG·R} = 1 for all R in L}. Let rho_0 be integrable (e.g. compactly supported), and use the Fourier transform f^(k) = ∫ f(r) e^{-ik·r} d^n r. Then the transform of rho = (Σ_{R∈L} δ(r−R)) * rho_0 is ((2π)^n/V) Σ_{G∈L*} F(G) δ(k−G), where F(k) = ∫ rho_0(r) e^{-ik·r} d^n r is the structure factor; equivalently, it is the product of the reciprocal comb ((2π)^n/V) Σ_{G∈L*} δ(k−G) and F(k). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`fm_conv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/CoefficientConvolutionOfSubCoefficients.lean#L62), [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207). Descriptions are in the pack.

**C6:** A screw axis or glide plane forces F(G) = 0 only for G in a restricted subset: for a screw axis, reflections along the axis (00l); for a glide plane, reflections in the plane (hk0 type).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The idea is right: screw axes cause serial extinctions and glide planes cause zonal extinctions. But the statement leaves the geometry implicit. It never says the axis is along c or that the glide plane is perpendicular to c. It also never says which reflections in each subset vanish, so it is too vague to check as written. A precise statement, proposed by a model: For an n_p screw axis parallel to c, F(00l) = 0 unless pl is a multiple of n; these are serial extinctions confined to the row of reciprocal-lattice points along the axis. For a glide plane perpendicular to c with glide vector t (a/2, b/2, (a+b)/2 or (a±b)/4), F(hk0) = 0 unless 2π G·t is a multiple of 2π (e.g., h = 2n for an a-glide); these are zonal extinctions confined to the zero-layer reciprocal-lattice plane parallel to the glide plane. Neither element imposes conditions on general hkl. Not yet confirmed by a person of the field.

### Band theory

**D1:** Generalized eigenfunctions (polynomially bounded) of the periodic Schrodinger operator are superpositions of Bloch waves; Bloch solutions exp(ik.r)u(r) with u L-periodic exist for each k, and k can be restricted to the Brillouin zone.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Polynomially bounded generalized eigenfunctions need not be superpositions of Bloch waves. Polynomial factors can appear (generalized Floquet solutions), for example at band edges. The statement also leaves the potential's hypotheses, the lattice and the energy of the Bloch solutions unspecified, and it bundles several facts into one. A precise statement, proposed by a model: Let H=-Δ+V on R^d, with V real, bounded (or suitably locally integrable) and periodic with respect to a lattice Γ. For each quasimomentum k in the Brillouin zone, H has Bloch solutions e^{ik·r}u_{n,k}(r), with u_{n,k} Γ-periodic, at the band energies E_n(k), and the spectrum of H is the union of these bands. Every polynomially bounded solution of Hu=λu is a finite sum of generalized Floquet solutions e^{ik·r}Σ_α r^α p_α(r) with Γ-periodic p_α (Kuchment–Pinchover); bounded solutions involve no polynomial factors. Not yet confirmed by a person of the field.

**D2:** Direct integral decomposition: The periodic Schrodinger operator H = -Delta + V(r) on L^2(R^n) is unitarily equivalent via the Floquet-Bloch transform to the direct integral over the first Brillouin zone B* of the fiber operators H(k) = (-i*grad + k)^2 + V(r) acting on L^2(R^n / L).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement puts no conditions on V beyond calling H "periodic." It never says that V is periodic with respect to the lattice L, and L itself is only introduced implicitly through R^n/L. Reed–Simon also assume regularity on V, for example V in L^2 of a unit cell for n ≤ 3, so that H is self-adjoint; without this, "H" and the fiber operators are not well-defined self-adjoint operators to which the decomposition applies. A precise statement, proposed by a model: Let L be a lattice in R^n with fundamental cell Q and Brillouin zone B*. Let V be real-valued and L-periodic, with enough regularity (e.g. V ∈ L^2(Q) for n ≤ 3, or V bounded) that H = -Δ + V is self-adjoint on L^2(R^n). Then the Floquet–Bloch transform U: L^2(R^n) → ∫^⊕_{B*} L^2(R^n/L) dk/|B*| is unitary, and U H U^{-1} = ∫^⊕_{B*} H(k) dk/|B*|, where H(k) = (-i∇ + k)^2 + V is the self-adjoint operator on L^2(R^n/L) with periodic boundary conditions. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (3): [`setIntegral_comp_add_of_lattice_periodic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ModuliProofs/FinrankTangentPELFamilyLeSymmetricDomain.lean#L414), [`setIntegral_cube`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/GlobalFields/TateThesis/LatticePoisson.lean#L197), [`setIntegral_periodic_eq_measure_mul_cube`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/KeyInNormalFormAndArchimedeanConstant.lean#L35). Descriptions are in the pack.

**D3:** Band spectrum structure: For each k in the first Brillouin zone B*, the fiber operator H(k) has compact resolvent and therefore a purely discrete spectrum E_1(k) <= E_2(k) <= ... tending to infinity, and the spectrum of H on L^2(R^n) is the union over all n >= 1 of the compact intervals E_n(B*).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines H or its fibers H(k). It is meant to be the periodic Schrödinger operator H = -Δ + V with V periodic in a suitable class, decomposed by the Floquet–Bloch transform, but neither the operator nor any condition on V is stated. It also uses n both for the dimension of R^n and for the band index. A precise statement, proposed by a model: Let H = -Δ + V on L^2(R^d), where V is real and periodic with respect to a lattice Γ, and V lies in L^2_loc (d ≤ 3) or in the appropriate L^p class over the unit cell in higher dimensions. Write H = ∫⊕_{B*} H(k) dk/|B*| through the Floquet–Bloch decomposition, with H(k) acting on the unit cell under quasi-periodic boundary conditions. Then each H(k) has compact resolvent, with eigenvalues E_1(k) ≤ E_2(k) ≤ … → ∞ that depend continuously on k, and σ(H) = ⋃_{m≥1} E_m(B*), where each E_m(B*) is a compact interval. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`exists_hilbertBasis_eigenvectors`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/CompactSelfAdjoint.lean#L138), [`exists_hilbertBasis_eigenvectors_hasSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/CompactSelfAdjoint.lean#L157), [`fd_of_compact`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/IntegrableConvolution/JointEx.lean#L366), [`finite_eigenvalues_norm_ge`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/CompactSelfAdjoint.lean#L91). Descriptions are in the pack.

**D4:** Time-reversal symmetry of energy bands: If the periodic potential V(r) is real-valued and there is no magnetic field, then the energy bands satisfy E_n(-k) = E_n(k) for all k in the first Brillouin zone.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`star_apply_eq_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/InertPlaceLatticeStabiliserFixesVacuum.lean#L278). Descriptions are in the pack.

**D5:** Group velocity identity: Where an energy band E_n(k) is smooth, its gradient with respect to crystal momentum k equals the expectation value of the velocity operator: grad_k E_n(k) = <u_{n,k} | (-i*grad + k) | u_{n,k}> (in units where hbar = m = 1).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`setIntegral_fderiv_eq_zero_of_lattice_periodic`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ModuliProofs/FinrankTangentPELFamilyLeSymmetricDomain.lean#L430). Descriptions are in the pack.

**D6:** For an isolated band with a smooth, periodic-in-k choice of Bloch functions, the Wannier functions w(r-R) = (V/(2π)^n)∫_{B*} e^{-ik.R} ψ_k(r) dk are orthonormal and span the band subspace, with ψ_k normalized per unit cell.

Answer: no match found.

### Space group classification

**R1:** Space groups are classified via the point group and cohomology H^2 of the point group with lattice coefficients (extensions of the point group by the translation lattice).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too loose to check. Knowing the abstract point group is not enough: you need the arithmetic crystal class, meaning the faithful integral action of P on L. Space groups up to isomorphism (affine equivalence) also correspond to orbits of H^2(P,L) under the normalizer N_{GL(L)}(P), not to elements of H^2 itself. A precise statement, proposed by a model: Fix a lattice L ≅ Z^n and a finite subgroup P ≤ GL(L) acting faithfully on L (an arithmetic crystal class). Then n-dimensional space groups with translation lattice L and this arithmetic class correspond to elements of H^2(P,L) ≅ H^1(P,R^n/L), with the zero class giving the symmorphic group (Zassenhaus). Two such groups are isomorphic (equivalently, affinely equivalent) if and only if their classes lie in the same orbit of the normalizer N_{GL(L)}(P) acting on H^2(P,L). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`classes`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/CommutativeAlgebra/InjectiveComplexProductSectionMapQuasiIso.lean#L264). Descriptions are in the pack.

### Representation of space groups

**R2:** Irreducible representations of a space group are classified by the little group of k and its small representations; Bloch states at k transform under them.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check: it does not say how the classification works. The correct construction is induction from the allowed (small) irreps of the little group G_k, whose translations act by exp(-ik·t), with one choice of k per star. It also blurs which group the Bloch states transform under, since the degenerate Bloch states at a single k carry a small irrep of G_k, while the full space-group irrep is spanned by Bloch states over the whole star of k. A precise statement, proposed by a model: Every irreducible representation of a space group G is equivalent to a representation induced from an allowed irreducible representation of the little group G_k, meaning one in which each pure translation {E|t} is represented by exp(-ik·t) times the identity. Distinct stars of k, or inequivalent allowed irreps of G_k for the same representative k, give inequivalent irreps of G, and every irrep of G arises in this way. Bloch eigenstates with wavevector k that are degenerate by symmetry span an allowed irrep of G_k, and their images under G span the induced irrep, whose basis functions have wavevectors in the star of k. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (5): [`UpperTheory.Reformulated.B.Ra6.irr_iff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/CuspidalDescent/GLDenseRanges/CountE.lean#L1237), [`coind_irreducible`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/FiniteDimensionalOfIrr.lean#L987), [`exists_weight_idempotent`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CharacterTheory/IrreducibleCharacterLinearOrInducedAbelianByPrim.lean#L153), [`induced_trivial_iso_permutation`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/TorsionBoundsChains/Shapiro.lean#L47) and 1 more. Descriptions are in the pack.

### Structure factor definition

**R3:** Diffraction intensity in the kinematic approximation is proportional to |F(G)|^2, with F(G) = sum_j f_j exp(-iG.r_j) over the basis atoms.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`norm_expSum_shift`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SumIntervalIntegralLeOfSpaced.lean#L70), [`norm_exp_real_I`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/TubeFourierExpansion.lean#L71), [`norm_latticeFourier_phase`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/SummableLatticeExpNegPiMulNormSqDiv.lean#L25). Descriptions are in the pack.

### Periodic operators spectrum

**R4:** The spectrum of a periodic Schrodinger operator is purely absolutely continuous (Thomas, Kuchment).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say which operator is meant: -Δ+V on R^n, V real, periodic with respect to a full-rank lattice, and V in a suitable local integrability class. Thomas's theorem and its extensions are proved only under such hypotheses. The phrase also reaches beyond them: periodic operators on graphs (e.g. the kagome or Lieb lattice) and magnetic periodic operators (e.g. the Landau Hamiltonian) can have flat bands, i.e. eigenvalues of infinite multiplicity. A precise statement, proposed by a model: Let H = -Δ + V on L^2(R^n), where V is real-valued, periodic with respect to a lattice Γ ≅ Z^n, and lies in a suitable class (e.g. V ∈ L^2_loc for n ≤ 3, or more generally V ∈ L^{n/2}_loc / L^r_loc with r > n/2 as in later work). Then the spectrum of H is purely absolutely continuous; it is a union of bands with no eigenvalues and no singular continuous part (Thomas 1973; see Reed–Simon IV, XIII.16, and Kuchment's Floquet theory). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exists_tube_fourierCoeff`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/NormLeTsumOfCubeFourierCoeffLe.lean#L263). Descriptions are in the pack.

### Topological band invariants

**R5:** The Chern number of an isolated band's Bloch bundle over the Brillouin torus is an integer obstructing exponentially localized Wannier functions.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not fix the dimension, and in 3D there are three first Chern numbers, not one. It also does not say what 'obstructing' means: exponentially localized Wannier functions exist if and only if the Chern number(s) vanish. A precise statement, proposed by a model: For an isolated band (or family of bands, separated by a gap from the rest of the spectrum) of a periodic Schrödinger operator in dimension d ≤ 3, the Bloch bundle over the Brillouin torus T^d has integer first Chern numbers (one for d = 2, three for d = 3). Exponentially localized composite Wannier functions exist if and only if all these Chern numbers vanish, which is the case in particular under time-reversal symmetry (Panati 2007). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`_root_.GlobalTheory.exists_smooth_periodic_partition_of_unity`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ModuliProofs/ExistsSmoothPeriodicPartitionOfUnity.lean#L176). Descriptions are in the pack.
