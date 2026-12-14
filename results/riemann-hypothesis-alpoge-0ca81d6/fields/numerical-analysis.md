# What the proof holds for numerical analysis and scientific computing

**In short:** Of the 30 facts on this list, the proof holds a full statement for 0 and a special case for 4. For 17 it holds only general lemmas, and for 9 no match was found. On its route, the proof relies on 2 published results that the field uses itself and 1 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 0 | 0 |
| a special case | 4 | 7 |
| only a lemma that a proof of it could use | 17 | 21 |
| no match found | 9 | 2 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Approximation and interpolation | 5 | 0 | 2 | 2 | 1 |
| Numerical integration | 5 | 0 | 0 | 3 | 2 |
| Numerical linear algebra | 5 | 0 | 1 | 3 | 1 |
| Iterative methods and nonlinear equations | 4 | 0 | 1 | 2 | 1 |
| Discretisation of differential equations | 6 | 0 | 0 | 3 | 3 |
| Floating-point error analysis | 1 | 0 | 0 | 1 | 0 |
| Qr and least squares | 1 | 0 | 0 | 1 | 0 |
| Fast fourier transform | 1 | 0 | 0 | 1 | 0 |
| Runge-kutta convergence | 1 | 0 | 0 | 0 | 1 |
| Lax equivalence for pde | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/numerical-analysis.needs.json` and `packs/numerical-analysis.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+numerical-analysis%3A+); the form asks for the same three things.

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

- **A definition:** [inUJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/RealPlaceAnalysis/Complexify.lean#L12) [definition that the proof introduces]. J-unitary (hyperbolic) matrices are used in hyperbolic QR and indefinite factorization algorithms. In the proof: a definition of the proof that 5,484 declarations need; its statement needs 1 definitions of the proof.
- **A definition:** [UJset](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SharpRestriction/CuspSpanNormBounds/RelevantZeroGramTerms.lean#L70) [definition that the proof introduces]. J-unitary hyperbolic transformations are used in hyperbolic QR factorization and Cholesky downdating algorithms. In the proof: a definition of the proof that 1,640 declarations need; its statement needs 2 definitions of the proof.

About objects the field works with, named by both models:

- **A definition:** [IsMultiHomog](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/IsIntersectionFamily.lean#L19) [definition that the proof introduces]. Multihomogeneous homotopy continuation for polynomial systems uses multihomogeneous structure and multidegrees to build start systems. In the proof: a definition of the proof that 5,897 declarations need; its statement needs 1 definitions of the proof.

One of the two models named 16 more; they are in `packs/numerical-analysis.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| A1 | [`approx`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/RegularisedSiegelWeil/SingularNullSets/LPosExt.lean#L57) | special case | read against the Lean statement | not found in the base library by the checks; a model names `ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints` in Mathlib as a special case of it (not certified) | no |
| A5 | [`_root_.GlobalTheory.T.exists_orthogonalProjection_posDef_sesquilinear_finiteDim`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/KTypeProjectionOfKFinite.lean#L163) | special case | both models | not found in the base library by the checks | no |
| A5 | [`exists_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LineKroneckerRightMatrixConjTranspose.lean#L88) | special case | both models | in the base library: follows in a few lines from `Submodule.isCompl_orthogonal` (a proof compiled) | yes |
| A5 | [`exists_proj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/TypeOrthOfAvTied.lean#L20) | special case | both models | not found in the base library by the checks | yes |
| A5 | [`exists_projL`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/TraceFormula/GlobalTraceComparison/AutomorphicRepresentations/PiTermEqTraceSumOfDegreeFourTest.lean#L383) | special case | both models | not found in the base library by the checks; a model names `Submodule.sub_starProjection_mem_orthogonal` in Mathlib as a more general fact (not certified) | yes |
| A5 | [`starProjection_mem_and_sub_mem_orthogonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/DualPl.lean#L225) | special case | both models | in the base library: follows in a few lines from `Submodule.sub_starProjection_mem_orthogonal` (a proof compiled) | yes |
| C1 | [`cz_svd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/Divisibility/BrJoint.lean#L727) | special case | both models | not found in the base library by the checks | yes |
| C1 | [`exists_orthonormalBasis_singularValues`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSvd.lean#L14) | special case | both models | not found in the base library by the checks | yes |
| C1 | [`exists_svd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSvd.lean#L102) | special case | both models | not found in the base library by the checks | no |
| C1 | [`exists_svd_singularValues`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSvd.lean#L77) | special case | both models | not found in the base library by the checks | no |
| D1 | [`exists_fixed`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/ContractI.lean#L98) | special case | both models | not found in the base library by the checks | no |
| D1 | [`fixB`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/RegularSemisimpleFibres/FrobeniusLocalPairs/StrictNear.lean#L25) | special case | both models | not found in the base library by the checks | yes |
| D1 | [`fix_ex`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/OpenNear.lean#L52) | special case | both models | not found in the base library by the checks | no |

## Every fact on the list

### Approximation and interpolation

**A1:** Every continuous real-valued function on a closed bounded interval [a, b] can be uniformly approximated to any desired accuracy by a polynomial.

Answer: a special case.

- [`approx`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/RegularisedSiegelWeil/SingularNullSets/LPosExt.lean#L57) (a special case; read against the Lean statement; not found in the base library by the checks; a model names `ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints` in Mathlib as a special case of it (not certified)): Let X be a topological space and let A be a complex subalgebra of continuous functions from X to the complex numbers that is closed under complex conjugation and separates points. Let K be a compact subset of X and b in A a function vanishing outside K, and let g be a continuous complex function with g(x) ≠ 0 implying b(x) = 1. For every ε > 0, there exists h in A such that |h(x) − g(x)| ≤ ε|b(x)| for all x in X.
- Lemmas that a proof could use (1): [`approx_id`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/RankOneTori/KDense.lean#L65). Descriptions are in the pack.

**A2:** If f is (n+1)-times continuously differentiable on [a, b] and p is the unique polynomial of degree at most n interpolating f at n+1 distinct nodes x_0, ..., x_n in [a, b], then for every x in [a, b] there exists xi in (a, b) such that f(x) - p(x) = (f^(n+1)(xi) / (n+1)!) * prod_{i=0}^n (x - x_i).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`X_sub_mul_basis`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/CharacterGerms/RowTiePProjLieSelf.lean#L794), [`bwp_eval_eq_lagrange`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LatAll.lean#L65), [`coeff_card_sub_one_eq_sum_eval_div_prod_sub`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/HighestWeights/PieriRules/WeylSum.lean#L31), [`dc_X_sub_mul_basis`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/TensorRepresentations/DecompA.lean#L38) and 1 more. Descriptions are in the pack.

**A3:** Chebyshev equioscillation: p of degree at most n is best uniform approximation to continuous f iff f-p attains its max modulus with alternating signs at n+2 ordered points.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says where f is continuous or where the maximum is taken. The theorem needs f to be real-valued and continuous on a compact interval [a,b], with the n+2 alternation points in that interval. On a general domain, such as the complex plane, two disjoint intervals, or a finite set with fewer than n+2 points, the characterization can fail. A precise statement, proposed by a model: Let f be real-valued and continuous on [a,b], and let p be a real polynomial of degree at most n. Then p is the best approximation to f in the sup norm on [a,b] if and only if there are points a ≤ x_0 < x_1 < … < x_{n+1} ≤ b with f(x_j) − p(x_j) = σ(−1)^j ‖f − p‖_∞ for a fixed σ ∈ {±1}, i.e. the error equioscillates at at least n+2 points. Not yet confirmed by a person of the field.

**A4:** If p_n is the degree-n polynomial interpolant of a continuous function f on [a, b] and p_n^* is the best uniform polynomial approximation of degree n, then ||f - p_n||_inf <= (1 + Lambda_n) * ||f - p_n^*||_inf, where Lambda_n is the Lebesgue constant of the interpolation nodes.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`bwp_eval_eq_lagrange`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LatAll.lean#L65), [`interp1`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/WeightedL2BoundedMul.lean#L17), [`lag_abs_sum_le_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/AutomorphicTheory/BesselWaveGrids/FourLeOfFive.lean#L170), [`poly_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/IsAdmissibleSplittingCharPairMulTwist.lean#L10561). Descriptions are in the pack.

**A5:** If V is a closed subspace of a Hilbert space H and f is in H, then there exists a unique v in V minimizing ||f - v||, and it is characterized by the orthogonality condition that f - v is orthogonal to every element of V.

Answer: a special case.

- [`_root_.GlobalTheory.T.exists_orthogonalProjection_posDef_sesquilinear_finiteDim`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/KTypeProjectionOfKFinite.lean#L163) (a special case; judged by both models; not found in the base library by the checks): Let M be a complex vector space with a sesquilinear form b, and let F be a finite-dimensional subspace of M on which b is positive definite (its real part is positive on nonzero vectors) and Hermitian (b(x,y) is the complex conjugate of b(y,x) for x, y in F). Then there exists a linear map e from M to M whose values all lie in F and which satisfies b(e(x), f) = b(x, f) for every x in M and every f in F.
- [`exists_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LineKroneckerRightMatrixConjTranspose.lean#L88) (a special case; judged by both models; in the base library: follows in a few lines from `Submodule.isCompl_orthogonal` (a proof compiled)): Let V be a complex vector space, H a complex inner product space, and ι a linear map from V to H. Let R be a finite-dimensional subspace of V and w an element of V. Then there exists u in R such that, for every v in R, the inner product of ι(v) with ι(w − u) is zero.
- [`exists_proj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/TypeOrthOfAvTied.lean#L20) (a special case; judged by both models; not found in the base library by the checks): Let V be a complex vector space with a sesquilinear form B, and let S be a finite-dimensional subspace of V on which B is Hermitian and positive definite. Then for every vector u in V there is a vector p in S such that u minus p is B-orthogonal to every vector of S.
- [`exists_projL`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/TraceFormula/GlobalTraceComparison/AutomorphicRepresentations/PiTermEqTraceSumOfDegreeFourTest.lean#L383) (a special case; judged by both models; not found in the base library by the checks; a model names `Submodule.sub_starProjection_mem_orthogonal` in Mathlib as a more general fact (not certified)): Let F be a complex vector space equipped with a sesquilinear form B that is Hermitian (B(a,b) is the complex conjugate of B(b,a)) and positive definite (the real part of B(a,a) is positive for nonzero a). For every finite-dimensional subspace S of F, there exists a linear map P from F to itself, taking values in S, such that x minus P(x) is B-orthogonal to every vector of S for all x in F.
- [`starProjection_mem_and_sub_mem_orthogonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/DualPl.lean#L225) (a special case; judged by both models; in the base library: follows in a few lines from `Submodule.sub_starProjection_mem_orthogonal` (a proof compiled)): For a closed subspace K of a real inner product space E and a vector x in E, the orthogonal projection of x onto K lies in K, and the difference between x and this projection lies in the orthogonal complement of K.
- Lemmas that a proof could use (1): [`inner_x_P`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/ArithmeticGapBounds/SGapOf.lean#L78). Descriptions are in the pack.

### Numerical integration

**B1:** If L is a linear functional of the suitable form (e.g. built from point evaluations and integrals) vanishing on polynomials of degree at most k, then for f in C^(k+1)[a,b], L(f) = integral f^(k+1)(t) K(t) dt with K(t) = (1/k!) L_x((x-t)_+^k).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The class of admissible functionals is left vague ("of the suitable form"), and the integration interval is not given. The theorem needs L to be a specific kind of functional: a finite combination of point evaluations of f and of its derivatives of order at most k, together with integrals of such terms over [a,b]. Only then can L be interchanged with the integral in Taylor's formula. A precise statement, proposed by a model: Let L(f) = Σ_i Σ_{j≤k} [α_{ij} f^{(j)}(x_{ij}) + ∫_a^b β_{ij}(x) f^{(j)}(x) dx], with points x_{ij} in [a,b] and integrable weights β_{ij}, and suppose L(p)=0 for every polynomial p of degree at most k. Then for every f in C^{k+1}[a,b], L(f) = ∫_a^b f^{(k+1)}(t) K(t) dt, where K(t) = (1/k!) L_x((x−t)_+^k). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`integral_indicator_Ici_deriv_eq_sub_of_hasDerivAt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SumRpowZerosLe.lean#L434), [`integral_kernel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/ComplexAnalyticSets/PRegLelongAnnulus.lean#L259). Descriptions are in the pack.

**B2:** An n-point Gaussian quadrature rule with respect to a positive weight function w on [a, b], using the roots of the degree-n orthogonal polynomial for w as nodes, integrates all polynomials of degree at most 2n - 1 exactly.

Answer: no match found.

**B3:** All weights of an n-point Gaussian quadrature rule with respect to a positive weight function on [a, b] are strictly positive, and their sum equals the integral of the weight function over [a, b].

Answer: no match found.

**B4:** If f is twice continuously differentiable on [a, b], then the error of the composite trapezoidal rule with m equal subintervals of length h = (b - a)/m is -((b - a)/12) * h^2 * f''(xi) for some xi in (a, b).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`taylor2`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/BlockHeckeSlices/CuspidalNormBounds/CompShift.lean#L265). Descriptions are in the pack.

**B5:** If f is (2m+2)-times continuously differentiable on [a, b] and h = (b - a)/n, then the difference between the composite trapezoidal rule and the integral of f over [a, b] equals a sum of even-order derivative differences at a and b weighted by Bernoulli numbers and powers of h, plus a remainder proportional to h^(2m+2) * f^(2m+2)(xi).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. In the Euler–Maclaurin expansion of the trapezoidal error, the boundary terms are differences of odd-order derivatives, f^(2k-1)(b) - f^(2k-1)(a). The even powers h^(2k) multiply them, not even-order derivatives, so the statement names the wrong derivatives. A precise statement, proposed by a model: If f ∈ C^(2m+2)[a,b] and h = (b-a)/n, then T(h) - ∫_a^b f dx = Σ_{k=1}^m (B_{2k}/(2k)!) h^{2k} (f^(2k-1)(b) - f^(2k-1)(a)) + (B_{2m+2}/(2m+2)!) h^{2m+2} (b-a) f^(2m+2)(ξ) for some ξ ∈ (a,b), where the B_j are the Bernoulli numbers. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`polybound_big`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/BernoulliNumbers/BUpper.lean#L29). Descriptions are in the pack.

### Numerical linear algebra

**C1:** Every m-by-n real or complex matrix A can be factored as A = U * Sigma * V^*, where U is m-by-m unitary, V is n-by-n unitary, and Sigma is m-by-n diagonal with non-negative real entries in non-increasing order.

Answer: a special case.

- [`cz_svd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/Divisibility/BrJoint.lean#L727) (a special case; judged by both models; not found in the base library by the checks): Let N be a natural number and let g be an N-by-N complex matrix whose determinant is a unit (nonzero). Then there exist unitary N-by-N matrices u and v and a complex vector z of length N such that g equals u times the diagonal matrix with entries z times v.
- [`exists_orthonormalBasis_singularValues`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSvd.lean#L14) (a special case; judged by both models; not found in the base library by the checks): Let E and F be finite-dimensional complex inner product spaces of dimensions q and p, and let T be a complex linear map from E to F. Then there exist orthonormal bases u of F and v of E such that, for all indices i and j, the inner product of u i with T applied to v j equals the i-th singular value of T when i and j coincide and is zero otherwise.
- [`exists_svd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSvd.lean#L102) (a special case; judged by both models; not found in the base library by the checks): For all natural numbers p and q and every p-by-q complex matrix B, there exist a unitary p-by-p matrix U and a unitary q-by-q matrix V and a real-valued sequence h, such that B equals U times the p-by-q matrix whose diagonal entries are the real values h i (and whose off-diagonal entries are zero), times the conjugate transpose of V.
- [`exists_svd_singularValues`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSvd.lean#L77) (a special case; judged by both models; not found in the base library by the checks): For any p-by-q complex matrix B, there exist unitary matrices U of size p and V of size q such that B equals U times a rectangular diagonal matrix of singular values times the conjugate transpose of V. In other words, B admits a singular value decomposition with unitary factors.
- Lemmas that a proof could use (3): [`exists_sing`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/NormFockLSqLe.lean#L202), [`exists_unitary_diagonal_of_isHermitian`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/MeasureDecomposition/AdaptedBasisInstance.lean#L49), [`exists_unitary_diagonal_of_isHermitian`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/MeasureDecomposition/InstAll.lean#L143). Descriptions are in the pack.

**C2:** For any matrix A with rank at least k, truncated SVD A_k is a best rank-k approximation in spectral and Frobenius norms (Eckart-Young-Mirsky); the spectral error is sigma_{k+1}, the Frobenius error is sqrt(sum_{j>k} sigma_j^2).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_svd_singularValues`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSvd.lean#L77). Descriptions are in the pack.

**C3:** If A is a diagonalizable n-by-n matrix with A = V * D * V^(-1) and E is an n-by-n perturbation matrix, then every eigenvalue mu of A + E satisfies min_{lambda in spec(A)} |mu - lambda| <= kappa_p(V) * ||E||_p, where kappa_p(V) = ||V||_p * ||V^(-1)||_p is the condition number of V.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says that D is diagonal, i.e. that the columns of V are eigenvectors of A, and it never says what p is. The bound fails for a general similarity transform. For example, take V = I and D = A with A = [[0,M],[0,1]] and E having eps in the (2,1) entry; then A+E has an eigenvalue near -M*eps, which is far more than kappa(I)*||E|| = eps from spec(A). A precise statement, proposed by a model: (Bauer–Fike) Let A be an n-by-n complex matrix with A = V D V^(-1), where D = diag(lambda_1,...,lambda_n) and V is nonsingular. Let E be any n-by-n matrix and let 1 <= p <= infinity. Then every eigenvalue mu of A+E satisfies min_i |mu - lambda_i| <= kappa_p(V) ||E||_p, where kappa_p(V) = ||V||_p ||V^(-1)||_p and ||.||_p is the operator norm induced by the vector p-norm. Not yet confirmed by a person of the field.

**C4:** If A is an invertible n-by-n matrix, A * x = b, and (A + dA) * (x + dx) = b + db with ||A^(-1)|| * ||dA|| < 1, then ||dx|| / ||x|| <= (kappa(A) / (1 - kappa(A) * ||dA|| / ||A||)) * (||dA|| / ||A|| + ||db|| / ||b||).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bound itself is the standard one, but the statement leaves out two assumptions: b ≠ 0 (so x ≠ 0 and the ratios ||dx||/||x|| and ||db||/||b|| are defined), and that ||·|| is a vector norm with its induced (subordinate) matrix norm, with κ(A) = ||A||·||A^(-1)||. A precise statement, proposed by a model: Let ||·|| be a vector norm with its induced matrix norm, A invertible n-by-n, κ(A) = ||A||·||A^(-1)||, b ≠ 0, Ax = b, and (A+dA)(x+dx) = b+db with ||A^(-1)||·||dA|| < 1. Then A+dA is invertible and ||dx||/||x|| ≤ (κ(A)/(1 − κ(A)||dA||/||A||))·(||dA||/||A|| + ||db||/||b||). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`hasFDerivAt_matrix_inv_of_det_ne_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/LineLatticeClassMeanTraceFormDualLattice.lean#L425). Descriptions are in the pack.

**C5:** Every eigenvalue of an n-by-n complex matrix A lies within at least one Gershgorin disc D(a_ii, R_i) in the complex plane, where R_i = sum_{j != i} |a_ij|; moreover, if a union of k discs is disjoint from the remaining n - k discs, it contains exactly k eigenvalues counted with algebraic multiplicity.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`goal1`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Lemmata/GeneralBFactRightBis/Imports.lean#L14). Descriptions are in the pack.

### Iterative methods and nonlinear equations

**D1:** If T is a contraction mapping on a non-empty complete metric space X, meaning d(T(x), T(y)) <= q * d(x, y) for some q < 1 and all x, y in X, then T has a unique fixed point x^* in X, and the iteration x_{k+1} = T(x_k) converges to x^* for any starting point x_0 in X.

Answer: a special case.

- [`exists_fixed`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/ContractI.lean#L98) (a special case; judged by both models; not found in the base library by the checks): Let E be a valued field, let e be a point of E^n, and let r and ρ be elements of its value group with ρ < 1. Suppose F maps E^n to itself, sends every point of the closed polydisc of radius r about e into that polydisc, and is a contraction with factor ρ on it, meaning that for points x, y in the polydisc, the coordinatewise distance of F x and F y is bounded by ρ times the distance of x and y. Then F has a fixed point x in that polydisc.
- [`fixB`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/RegularSemisimpleFibres/FrobeniusLocalPairs/StrictNear.lean#L25) (a special case; judged by both models; not found in the base library by the checks): Let ι be a finite index set, and let E be a valued field with a value-like ordering, with r and c elements of the value group, c < 1. Suppose F maps tuples indexed by ι to tuples, such that whenever all components of a tuple have valuation at most r, each component of F of that tuple also has valuation at most r, and F is a contraction by factor c in the valuation sense on such bounded tuples. Then there exists a tuple u, all of whose components have valuation at most r, that is a fixed point of F.
- [`fix_ex`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/Convolution/TwistedLocalOrbits/OpenNear.lean#L52) (a special case; judged by both models; not found in the base library by the checks): Let f be a self-map of the space of matrices (indexed by two finite types) with entries in a valued field E, and let c and R be elements of the value group with c < 1. Suppose f maps every matrix whose entries have valuation at most R to such a matrix, and f is a contraction by factor c in the valuation metric on that set; then f has a fixed point among matrices with all entries of valuation at most R.
- Lemmas that a proof could use (3): [`exists_lim_of_norm_sub_le_pow`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/LiftingTheoremPhiModulesExactTriple.lean#L632), [`exists_tendsto`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/LocalTheory/ArchimedeanBumps/SliceAn.lean#L55), [`sub_id_bij_of_contracting`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SubIdBijOfContracting.lean#L19). Descriptions are in the pack.

**D2:** If f is twice continuously differentiable in a neighborhood of a simple root x^* (so f(x^*) = 0 and f'(x^*) != 0), then there exists a neighborhood of x^* such that for any initial guess x_0 in that neighborhood, Newton's method converges quadratically to x^*.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (5): [`contDiffAt_of_differentiableOn`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/DifferentiableOnOfTendstoLocallyUniformlyOn.lean#L329), [`differentiableAt_deriv_of_contDiffAt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/L2DbarEstimates/LeviForms/EventuallyDifferentiableAtOfContDiffAt.lean#L185), [`eventually_differentiableAt_of_contDiffAt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/L2DbarEstimates/LeviForms/EventuallyDifferentiableAtOfContDiffAt.lean#L192), [`newton_step`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/UnramifiedIntegrals/KurNewton.lean#L91) and 1 more. Descriptions are in the pack.

**D3:** If A is an n-by-n symmetric positive definite matrix with condition number kappa, then the k-th iterate x_k of the conjugate gradient method for A * x = b satisfies ||x_k - x^*||_A <= 2 * ((sqrt(kappa) - 1) / (sqrt(kappa) + 1))^k * ||x_0 - x^*||_A.

Answer: no match found.

**D4:** For an invertible n-by-n matrix A and right-hand side b, the k-th iterate x_k of GMRES minimizes the Euclidean norm of the residual ||b - A * x||_2 over all x in x_0 + K_k(A, r_0), where K_k(A, r_0) is the k-th Krylov subspace generated by A and r_0 = b - A * x_0.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`exists_orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LineKroneckerRightMatrixConjTranspose.lean#L88), [`exists_orthogonal_coefficients`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MetricProofs/IsotropicQuotientStructure.lean#L132), [`starProjection_eq_add_inf_orthogonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/VolumeMaximalCompactInterIsotropicFlagLevi.lean#L355), [`starProjection_mem_and_sub_mem_orthogonal`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/DualPl.lean#L225). Descriptions are in the pack.

### Discretisation of differential equations

**E1:** Given a properly posed linear initial-value problem and a consistent finite-difference approximation, stability of the scheme is both necessary and sufficient for convergence as the mesh size tends to zero.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the Lax–Richtmyer equivalence theorem, but it leaves out hypotheses the theorem needs. The scheme itself must be linear and, in Strikwerda's form, one-step (multistep schemes need a modified notion of stability). The mesh refinement path (h tied to k) and the norm in which stability and convergence are measured are also not specified. A precise statement, proposed by a model: Let a linear initial-value problem for a PDE be well-posed in a given norm. Let a linear one-step finite-difference scheme, with h = Λ(k) and Λ(k) → 0 as k → 0, be consistent with it. Then the scheme converges in that norm, for all initial data, as k → 0 if and only if it is stable in that norm. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`tele_lim`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/Reductions/LieScalar2.lean#L574). Descriptions are in the pack.

**E2:** A linear multistep method for ordinary differential equations is convergent if and only if it is both consistent (order at least 1) and zero-stable (all roots of its first characteristic polynomial have modulus at most 1, with roots of modulus 1 being simple).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`nodup_roots_of_derivative_ne_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ToricGeometry/NodupRootsOfDerivativeNeZero.lean#L73). Descriptions are in the pack.

**E3:** An A-stable linear multistep method for ordinary differential equations cannot have order of accuracy greater than 2, and the trapezoidal rule has the smallest error constant among all A-stable second-order linear multistep methods.

Answer: no match found.

**E4:** Let V be a Hilbert space, a(u, v) a continuous coercive bilinear form on V with continuity constant M and coercivity constant alpha, and V_h a closed subspace of V; then the Galerkin solution u_h in V_h to a(u, v) = L(v) satisfies ||u - u_h||_V <= (M / alpha) * inf_{v_h in V_h} ||u - v_h||_V.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what L and u are. L should be a bounded linear functional on V, u should be the solution in V of a(u, v) = L(v) for all v in V, and u_h should be defined by a(u_h, v_h) = L(v_h) for all v_h in V_h. As written, the equation a(u, v) = L(v) does not specify which test functions are used or which unknown is meant. A precise statement, proposed by a model: Let V be a Hilbert space, a a bilinear form on V with |a(u,v)| <= M||u|| ||v|| and a(v,v) >= alpha||v||^2, and L in V'. Let V_h be a closed subspace of V. Let u in V satisfy a(u,v) = L(v) for all v in V, and u_h in V_h satisfy a(u_h,v_h) = L(v_h) for all v_h in V_h. Then ||u - u_h||_V <= (M/alpha) inf_{v_h in V_h} ||u - v_h||_V (Céa's lemma). Not yet confirmed by a person of the field.

**E5:** Courant-Friedrichs-Lewy: for an explicit scheme to be convergent, the numerical domain of dependence must contain the analytical domain of dependence (a necessary condition, not sufficient).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The CFL theorem holds for a specified setting that the statement omits: hyperbolic equations and a refinement path with a fixed mesh ratio λ = k/h. The numerical domain of dependence is a discrete set of grid points, so 'contain' only makes sense in the limit as the grid is refined along that path. A precise statement, proposed by a model: For an explicit finite-difference scheme for a hyperbolic equation (e.g. u_t + a u_x = 0), with the mesh ratio λ = k/h held fixed as h, k → 0, a necessary condition for convergence (equivalently, for stability of a consistent scheme) is the following: the limit of the numerical domain of dependence at each point must contain the analytical domain of dependence. For the three-point scheme v_m^{n+1} = αv_{m-1}^n + βv_m^n + γv_{m+1}^n this is |aλ| ≤ 1. The condition is not sufficient. Not yet confirmed by a person of the field.

**E6:** If V is a Hilbert space, a(u, v) is a continuous coercive bilinear form on V, and L is a continuous linear functional on V, then there exists a unique u in V such that a(u, v) = L(v) for all v in V, and ||u||_V <= (1 / alpha) * ||L||_{V'}.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The symbol alpha in the stability bound is never defined. It should be the coercivity constant, i.e. a constant alpha > 0 with a(v, v) >= alpha ||v||_V^2 for all v in V, but the statement only says "coercive" and does not tie alpha to that condition. A precise statement, proposed by a model: Let V be a real Hilbert space and a(·,·) a bilinear form on V that is continuous (|a(u,v)| <= M ||u||_V ||v||_V) and coercive (a(v,v) >= alpha ||v||_V^2 for all v in V, with some alpha > 0). If L is a continuous linear functional on V, then there exists a unique u in V such that a(u, v) = L(v) for all v in V, and ||u||_V <= (1/alpha) ||L||_{V'} (Lax–Milgram). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`exists_inverse_of_coercive`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/ArchimedeanGelfandKernels/FriedrichsKernels/AsmKerOne.lean#L1440), [`lower_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/ThetaLifts/LatticeBasics/SchwartzFunctionalEqZeroOfDense.lean#L457), [`norm_le_of_coercive`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/InvHodgeMetricGramMumfordGoodGrowthBoundaryChart.lean#L256), [`qcs_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/OrbitalBoundsConclusion/TermsAtPtFinite.lean#L38). Descriptions are in the pack.

### Floating-point error analysis

**R1:** Backward stability: the computed result is the exact result for slightly perturbed data; with unit roundoff u, fl(x op y) = (x op y)(1+delta), |delta| <= u.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement joins two different facts: an informal definition of backward stability, with 'slightly perturbed' never quantified, and the standard model of floating-point arithmetic. The standard model is also missing its hypotheses: op must be one of +, −, ×, /, and the result must lie in range, with no overflow or underflow. A precise statement, proposed by a model: Standard model (Higham §2.2): if x and y are floating-point numbers, op ∈ {+, −, ×, /}, and x op y lies in the range of normalized floating-point numbers, then fl(x op y) = (x op y)(1+δ) with |δ| ≤ u, where u is the unit roundoff. Separately, an algorithm computing ŷ ≈ f(x) is backward stable if ŷ = f(x+Δx) for some Δx with |Δx| ≤ c·u·|x| (or ‖Δx‖ ≤ c·u·‖x‖) for a modest constant c. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`div_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTFinal.lean#L31), [`one_add_two_mul_pow_sub_one_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LocalZetaSumsAbsolutelyConvergentUniformStatement.lean#L265). Descriptions are in the pack.

### Qr and least squares

**R2:** The least squares solution satisfies the normal equations A^*A x = A^*b; Householder QR computes it backward stably.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. A, b and x are never introduced, and the full-column-rank hypothesis (A is m×n with m ≥ n and rank n) is left implicit, though it is needed for a unique solution and for the Householder QR stability theorem. The statement also joins two separate facts: the normal-equations characterization and the backward stability of the algorithm. A precise statement, proposed by a model: Let A ∈ C^{m×n}, m ≥ n, have full rank n, and let b ∈ C^m. The unique minimizer x of ||Ax − b||_2 satisfies A^*A x = A^*b. Separately, solving this problem by Householder QR (forming Q^*b implicitly, then back substitution) is backward stable: the computed x̃ exactly minimizes ||(A+δA)x̃ − b||_2 for some δA with ||δA||/||A|| = O(ε_machine). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (6): [`exists_orthogonal_mul_upper`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsHermiteReducedLatticeBasis.lean#L292), [`exists_square`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/ComplementaryBlockUnitaryForms.lean#L335), [`gram_posDef`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/Regularisation/PHodgeDerivative.lean#L49), [`norm_sq_eq_of_gram_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/SiegelLatticeTheory/CasimirReductionTheory/OneParameterDerivatives/TauReduction/BlockGramReduction/EmbeddingLinearIndependent.lean#L158) and 2 more. Descriptions are in the pack.

### Fast fourier transform

**R3:** The DFT of length n can be computed in O(n log n) operations by recursive splitting.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out the condition on n. Cooley–Tukey recursive splitting factors n = n1·n2, so its cost is O(n·(sum of the prime factors of n)). That is O(n log n) only when n is a power of 2, or more generally has bounded prime factors. For prime n there is nothing to split, so splitting alone leaves an O(n^2) DFT. An O(n log n) bound for every n needs additional methods such as Rader's or Bluestein's algorithm. A precise statement, proposed by a model: If n = 2^k, the radix-2 Cooley–Tukey FFT computes the length-n DFT in O(n log n) arithmetic operations by recursively splitting it into two DFTs of length n/2. More generally, for n = n1·n2 the DFT reduces to n1 DFTs of length n2 and n2 DFTs of length n1 plus O(n) twiddle multiplications, so the total cost is O(n log n) whenever the prime factors of n are bounded. For arbitrary n, including primes, O(n log n) is still achievable using Bluestein's or Rader's algorithm. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`dist_term`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/EisensteinModularTowers/PieceTLevelRaiseEqVp.lean#L395), [`rootSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/Turan2Main.lean#L356), [`root_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TypicalCurvesTangentAndBases.lean#L185), [`sum_split`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/LaplaceOperators/LaplaceFoundations/BasePointPsiExpFormula.lean#L370). Descriptions are in the pack.

### Runge-kutta convergence

**R4:** A one-step method with local error O(h^(p+1)) and Lipschitz increment function has global error O(h^p).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. This is the standard convergence theorem, but the statement leaves out what it needs. It does not say the integration interval is a fixed finite [x0, X], that the method starts from the exact initial value, or that the increment function is Lipschitz in y with a constant independent of h (in a neighbourhood of the exact solution, for h ≤ h0). Without these, the O(h^p) constant, which grows like e^{L(X−x0)}, is not uniform and the claim cannot be checked. A precise statement, proposed by a model: Let y(x) solve y' = f(x,y), y(x0) = y0, on a finite interval [x0, X]. Consider a one-step method y_{n+1} = y_n + h Φ(x_n, y_n, h), started from the exact value y0, whose local error satisfies ‖y(x+h) − y(x) − hΦ(x, y(x), h)‖ ≤ C h^{p+1}, with Φ Lipschitz in y (constant Λ) in a neighbourhood of the solution for 0 < h ≤ h0. Then for h sufficiently small, the global error satisfies ‖y(X) − y_N‖ ≤ h^p (C/Λ)(e^{Λ(X−x0)} − 1), so it is O(h^p) uniformly on [x0, X]. Not yet confirmed by a person of the field.

### Lax equivalence for pde

**R5:** Von Neumann analysis: a constant-coefficient scheme is stable in L2 iff the amplification factor satisfies |g(theta)| <= 1 + C*dt.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The equivalence holds only for one-step schemes for a scalar equation. For multistep schemes, and for systems with an amplification matrix, a bound on |g| is necessary but not sufficient. The statement also does not say that C must be independent of theta, h and dt, or that the bound must hold for all theta and all sufficiently small h and dt. A precise statement, proposed by a model: A one-step finite difference scheme with constant coefficients for a scalar equation is stable in L2 if and only if there exist constants K and k0, h0 > 0, with K independent of theta, k and h, such that the amplification factor satisfies |g(theta, k, h)| <= 1 + K k for all theta in [-pi, pi], 0 < k <= k0 and 0 < h <= h0. For multistep schemes and systems, the condition must be replaced by conditions on the amplification polynomial roots or on uniform boundedness of powers of the amplification matrix. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`polybound_norm_fourier`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/BernoulliNumbers/BUpper.lean#L26). Descriptions are in the pack.
