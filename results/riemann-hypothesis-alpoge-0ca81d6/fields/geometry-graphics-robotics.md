# What the proof holds for computational geometry, computer graphics and robotics

**In short:** The proof holds no theorem that states a fact of this list in full or as a special case, when both judging models have to agree. For 13 of the 29 facts it holds general lemmas that a proof of the fact could use, and for 16 no match was found. Candidates that only one of the two models accepted are left off this page, because a single model is wrong too often; they are in the pack, marked. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 0 | 7 |
| only a lemma that a proof of it could use | 13 | 14 |
| no match found | 16 | 8 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Convexity and polytopes | 8 | 0 | 0 | 3 | 5 |
| Arrangements and incidence | 5 | 0 | 0 | 1 | 4 |
| Rotations and rigid motions | 4 | 0 | 0 | 3 | 1 |
| Projective geometry | 3 | 0 | 0 | 0 | 3 |
| Kinematics on lie groups | 4 | 0 | 0 | 4 | 0 |
| Rodrigues and quaternion rotation | 1 | 0 | 0 | 1 | 0 |
| Euler characteristic of polytopes | 1 | 0 | 0 | 1 | 0 |
| Upper bound theorem | 1 | 0 | 0 | 0 | 1 |
| Zone theorem | 1 | 0 | 0 | 0 | 1 |
| Delaunay and voronoi duality | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/geometry-graphics-robotics.needs.json` and `packs/geometry-graphics-robotics.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+geometry-graphics-robotics%3A+); the form asks for the same three things.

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

One of the two models named 11 more; they are in `packs/geometry-graphics-robotics.route.jsonl`.

## Facts with a full statement or a special case

None.

## Every fact on the list

### Convexity and polytopes

**A1:** If a point x in R^d lies in the convex hull of a set S, then x can be written as a convex combination of at most d + 1 points in S.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_max_indep`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GenusPolyhedralBounds/RelativeIndexClassSets/ExistsGlobalFamilyZeroChoice.lean#L45). Descriptions are in the pack.

**A2:** If F is a finite family of at least d + 1 convex subsets of R^d such that every d + 1 members of F have a nonempty intersection, then all members of F have a nonempty intersection.

Answer: no match found.

**A3:** Any set of d + 2 points in R^d can be partitioned into two disjoint subsets whose convex hulls intersect (Radon's theorem).

Answer: no match found.

**A4:** If A and B are two disjoint nonempty convex subsets of R^d, then there exists a nonzero vector v in R^d and a real number c such that v . x <= c <= v . y for all x in A and y in B.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`UpperTheory.V.ConeExtensionAcyclic.nerve_sep`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ConvexNerveComplexes/AcycSimp.lean#L418), [`exists_min_norm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KFiniteVectorsDense.lean#L25), [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**A5:** Every nonempty compact convex subset of R^d is the convex hull of its extreme points.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`exists_min_norm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KFiniteVectorsDense.lean#L25), [`exists_support`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsConjugateModelSameThetaFunctions.lean#L181). Descriptions are in the pack.

**A6:** A finite simple graph is the 1-skeleton of a 3-dimensional convex polyhedron if and only if it is planar and 3-vertex-connected.

Answer: no match found.

**A7:** The 1-skeleton of any d-dimensional convex polytope is d-vertex-connected (Balinski's theorem).

Answer: no match found.

**A8:** For any two nonempty compact subsets A and B of R^d, the d-th root of the Lebesgue measure of their Minkowski sum A + B is at least the sum of the d-th roots of the Lebesgue measures of A and B.

Answer: no match found.

### Arrangements and incidence

**B1:** For n points and m lines in R^2, the number of incidences is O(n^(2/3) m^(2/3) + n + m) (Szemerédi–Trotter).

Answer: no match found.

**B2:** For any finite set of points in the Euclidean plane R^2 that are not all collinear, there exists a line that passes through exactly two of the points.

Answer: no match found.

**B3:** There exist positive constants c1 and c2 such that for any finite set S of n points in R^2, either there is a line containing at least c1 * n points of S, or the number of distinct lines determined by pairs of points in S is at least c2 * n^2.

Answer: no match found.

**B4:** For every integer m >= 3, there exists an integer N such that any set of at least N points in general position in the plane contains m points that form the vertices of a convex m-gon.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`ex3`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CrystallineCechDeRhamRelationsTotalDetectZero.lean#L172). Descriptions are in the pack.

**B5:** For any connected planar graph embedded in the plane with V vertices, E edges, and F faces including the outer face, V - E + F = 2.

Answer: no match found.

### Rotations and rigid motions

**C1:** In 3-dimensional Euclidean space, any displacement of a rigid body such that a point on the rigid body remains fixed is equivalent to a single rotation about some axis that runs through the fixed point.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`UpperTheory.exists_fixed_rotation_basis_of_charpoly`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/BuildingsResidueChars/ExistsStarFixedRotationBasisOfCharpoly.lean#L54), [`exists_gl_isometry_mulVec_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HermitianTraceForms/ExistsGlIsometryCompEqOfNondegenerate.lean#L313). Descriptions are in the pack.

**C2:** For a vector v in R^3, a unit axis vector k in R^3, and an angle theta, the rotated vector v_rot is given by v_rot = v cos(theta) + (k x v) sin(theta) + k (k . v) (1 - cos(theta)).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`dbl_angle`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/SiegelWeilProof/HolomorphicContinuation/GlobalGaussLaws/LevFUnitary.lean#L67). Descriptions are in the pack.

**C3:** Every orientation-preserving rigid displacement in R^3 is a screw motion: rotation about a line followed by translation along that line (Chasles).

Answer: no match found.

**C5:** The group of unit quaternions S^3 is a 2-to-1 covering group of the special orthogonal group SO(3), with antipodal quaternions q and -q mapping to the same rotation matrix.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`bijective_quotient_comap_of_surjective`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TwistedOrbitalIntegralProductEqFinprodStatement.lean#L376), [`eq_of_ker`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/RigSp4.lean#L603), [`exists_quoEquiv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/HodgeTatePoints/RangeSubtypeEq.lean#L55). Descriptions are in the pack.

### Projective geometry

**D1:** In a projective plane over a field (or any Desarguesian plane), two triangles are perspective from a point iff perspective from a line (Desargues).

Answer: no match found.

**D2:** In a projective plane over a field, if the six vertices of a hexagon lie alternately on two lines, the three intersection points of opposite sides are collinear (Pappus).

Answer: no match found.

**D3:** For any four distinct collinear points in the projective line RP^1, their cross-ratio is invariant under all projective transformations.

Answer: no match found.

### Kinematics on lie groups

**E1:** The exponential map from the Lie algebra so(3) of 3x3 skew-symmetric matrices to the special orthogonal group SO(3) is surjective.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`exists_exp_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/RealQuotientBottomInvariantsEquiv.lean#L518), [`exists_skew_hermitian_log_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/HermitianFormRankFour.lean#L46), [`exp_mem_unitaryGroup`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/HarishChandraRegularity/CartanBasis.lean#L90), [`exp_skew`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/MatrixEntryNormSumUpperRightBlockElementPLe.lean#L595) and 2 more. Descriptions are in the pack.

**E2:** The exponential map from the Lie algebra se(3) of twists to the special Euclidean group SE(3) of rigid-body motions is surjective.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`eventually_exists_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/ClosedMatrixSubgroupTheorem.lean#L114), [`eventually_exp_of_mem`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LieAlgebraOfExpLocal.lean#L143). Descriptions are in the pack.

**E3:** For any rigid-body transformation g in SE(3) and any twist xi_hat in se(3), the adjoint map Ad_g(xi_hat) = g xi_hat g^(-1) maps se(3) to se(3) and relates spatial and body velocities.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The first claim, that conjugation by g maps se(3) into se(3), is correct. The second claim, that Ad_g 'relates spatial and body velocities', is too vague to check: it does not say which g (the current configuration g_st(t) of the body frame relative to the spatial frame) or in what direction the map goes (body to spatial). A precise statement, proposed by a model: For any g in SE(3) and xi_hat in se(3), g xi_hat g^(-1) lies in se(3); in twist coordinates, Ad_g = [[R, p_hat R],[0, R]] for g = (p, R). If g_st(t) is the configuration of a rigid body, with spatial velocity V^s_hat = g_st_dot g_st^(-1) and body velocity V^b_hat = g_st^(-1) g_st_dot, then V^s = Ad_{g_st} V^b. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`conj_mem_lie`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/HolomorphicFormFrameExpansion.lean#L29), [`conj_mem_lie`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/RealBands/BranchPack.lean#L195). Descriptions are in the pack.

**E4:** For X, Y sufficiently small in the Lie algebra of a matrix Lie group, exp(X)exp(Y)=exp(Z) with Z given by the convergent Baker–Campbell–Hausdorff series of nested brackets.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`tendsto_ad_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSmoothCuspFormFrechetModerateGrowthRepStatement.lean#L1047). Descriptions are in the pack.

### Rodrigues and quaternion rotation

**R1:** The rotation matrix of axis k and angle theta is exp(theta K)=I+sin(theta)K+(1-cos(theta))K^2, where K is the skew matrix of k.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The closed form (Rodrigues' formula) holds only when k is a unit vector, and the statement does not require this. For a non-unit k, exp(θK) is a rotation by angle θ‖k‖, and the right-hand side is generally not even a rotation matrix. A precise statement, proposed by a model: Let k ∈ R^3 be a unit vector (‖k‖=1) and K its skew-symmetric matrix (Kv = k × v). Then the rotation by angle θ about the axis k is exp(θK) = I + sin(θ)K + (1-cos(θ))K^2. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`exp_smul_mem_unitary`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/DerivativeUnitaryAction.lean#L162), [`exp_three`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/RealGroups/DiscreteSeries/DiscreteSeriesClassification/DiscreteSeriesExhaustion/MatrixCoefficientDecay/InfinitesimalCharacterPaths/ExhaustionLabels.lean#L211). Descriptions are in the pack.

### Euler characteristic of polytopes

**R2:** For a 3-polytope, V - E + F = 2; in general the Euler–Poincaré relation holds.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The first clause (V − E + F = 2 for a convex 3-polytope) is correct. The second clause, 'in general the Euler–Poincaré relation holds', never states the relation or says what 'in general' covers, so it cannot be checked and bundles a second theorem into the statement. A precise statement, proposed by a model: For a convex 3-polytope with V vertices, E edges and F facets, V − E + F = 2. More generally, for a convex d-polytope with f_i faces of dimension i, the Euler–Poincaré relation is f_0 − f_1 + f_2 − ... + (−1)^{d−1} f_{d−1} = 1 − (−1)^d. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`sum_finrank_homology_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CoherentCohomologyProofs/ProjectiveOfIsLocallyConstantFinrankFiber.lean#L416), [`sum_neg_one_pow_finrank_eq_add`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CoherentCohomologyProofs/SumNegOnePowFinrankEqZero.lean#L84). Descriptions are in the pack.

### Upper bound theorem

**R3:** A d-polytope with n vertices has O(n^floor(d/2)) faces, with equality for cyclic polytopes.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. "Equality" with an O-bound has no meaning, so the extremal part of the Upper Bound Theorem is not actually stated. The bound also needs d to be held fixed, since the constant hidden in O depends on d. A precise statement, proposed by a model: (Upper Bound Theorem, McMullen) For every d-polytope P with n vertices and every k, f_k(P) ≤ f_k(C_d(n)), where C_d(n) is the cyclic d-polytope with n vertices. Consequently, for fixed d, the total number of faces of P is O(n^⌊d/2⌋), and cyclic polytopes attain this order, Θ(n^⌊d/2⌋). Not yet confirmed by a person of the field.

### Zone theorem

**R4:** The zone of a line in an arrangement of n lines in the plane has complexity O(n).

Answer: no match found.

### Delaunay and voronoi duality

**R5:** The Delaunay triangulation is the projection of the lower convex hull of points lifted to the paraboloid.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement omits the general-position hypothesis that no four points are cocircular. Without it, the projected lower hull can have non-triangular faces, so it is the Delaunay subdivision, not a triangulation. The lifting map z = x^2 + y^2 and the need for non-collinear points are also left implicit. A precise statement, proposed by a model: Let P be a finite set of points in the plane, not all collinear, and lift each p = (x, y) to p' = (x, y, x^2 + y^2) on the paraboloid. The vertical projection of the faces of the lower convex hull of the lifted points is the Delaunay subdivision of P. If no four points of P are cocircular, this subdivision is a triangulation and is the unique Delaunay triangulation of P; otherwise the Delaunay triangulations of P are exactly the triangulations that refine it. Not yet confirmed by a person of the field.
