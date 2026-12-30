# What the proof holds for zero-knowledge proofs and blockchain protocols

**In short:** Of the 28 facts on this list, the proof holds a full statement for 1 and a special case for 3. For 15 it holds only general lemmas, and for 9 no match was found. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 3 | 11 |
| only a lemma that a proof of it could use | 15 | 13 |
| no match found | 9 | 3 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Finite fields and polynomials | 5 | 1 | 1 | 3 | 0 |
| Error-correcting codes | 5 | 0 | 0 | 1 | 4 |
| Elliptic curves and pairings | 5 | 0 | 0 | 3 | 2 |
| Interactive proofs and commitments | 4 | 0 | 1 | 2 | 1 |
| Probability and number theory | 4 | 0 | 1 | 3 | 0 |
| Fast fourier transform | 1 | 0 | 0 | 1 | 0 |
| Schwartz-zippel for polynomial identity | 1 | 0 | 0 | 1 | 0 |
| Kzg commitment security | 1 | 0 | 0 | 0 | 1 |
| Fiat-shamir transform | 1 | 0 | 0 | 0 | 1 |
| Fri low-degree testing | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/zero-knowledge.needs.json` and `packs/zero-knowledge.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+zero-knowledge%3A+); the form asks for the same three things.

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

One of the two models named 4 more; they are in `packs/zero-knowledge.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| A4 | [`X_pow_sub_one_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IsUnitOneSubPow.lean#L48) | full statement | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `Polynomial.prod_multiset_X_sub_C_of_monic_of_roots_card_eq` in Mathlib as a more general fact (not certified) | yes |
| A4 | [`split_of_units`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/CommutativeAlgebra/CohomologyPuncturedAffineLine.lean#L200) | full statement | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |
| A3 | [`interp_any`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/PbHeadTopOfMkTop.lean#L1245) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `Lagrange.eval_interpolate_at_node` (a proof compiled) | yes |
| D5 | [`chk_div`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DChKer.lean#L66) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `Polynomial.sub_dvd_eval_sub` in Mathlib as a more general fact (not certified) | yes |
| E2 | [`lintegral_biUnion_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CountTypedOfVolumeStep.lean#L1331) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `MeasureTheory.lintegral_iUnion_le` (a proof compiled) | yes |

## Every fact on the list

### Finite fields and polynomials

**A1:** For any finite field F_q, the multiplicative group F_q^* of nonzero elements is cyclic of order q - 1.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`UpperTheory.V.Loc.finite_field_enough_roots_of_unity`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PadicHodgeTheory/FiniteFieldEnoughRootsOfUnity.lean#L21), [`exists_char_of_dvd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/SpreadLamOfLe.lean#L243), [`exists_gen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/UnramifiedIntegersTensorEqLetterwiseProductAinf.lean#L179). Descriptions are in the pack.

**A2:** For a nonzero polynomial P in F_q[X_1, ..., X_n] of total degree d and any finite subset S of F_q, the probability that P(r_1, ..., r_n) = 0 for uniformly random r_1, ..., r_n in S is at most d / |S|.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`card_le_natDegree_of_eval_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/LocDensFFIn.lean#L57), [`exists_eval_ne_zero_of_totalDegree_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/CMDeterminantIdeals/CMIdealValuations/LargeResidueExtensionLemma.lean#L30). Descriptions are in the pack.

**A3:** Given n distinct points x_1, ..., x_n in a field F and arbitrary values y_1, ..., y_n in F, there exists a unique polynomial P in F[X] of degree at most n - 1 such that P(x_i) = y_i for all 1 <= i <= n.

Answer: a special case.

- [`interp_any`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/PbHeadTopOfMkTop.lean#L1245) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `Lagrange.eval_interpolate_at_node` (a proof compiled)): Let ι be a finite index set, let node assign a distinct complex number to each index, and let f be any complex-valued function on ι. Then there is a polynomial q with complex coefficients such that q(node(i)) = f(i) for every i in ι.
- Lemmas that a proof could use (4): [`aeval_surjective`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/UnramifiedIntegersTensorEqLetterwiseProductAinf.lean#L41), [`bwp_eval_eq_lagrange`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LatAll.lean#L65), [`evb`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/EtaleCohomology/DivisorCycles/FinStruct.lean#L925), [`interpN`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/WeightedL2BoundedMul.lean#L28). Descriptions are in the pack.

**A4:** For a cyclic subgroup H of F_q^* of order n, the monic polynomial Z_H(X) = X^n - 1 vanishes on H and equals the product of (X - h) over all h in H.

Answer: a full statement.

- [`X_pow_sub_one_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IsUnitOneSubPow.lean#L48) (a full statement; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `Polynomial.prod_multiset_X_sub_C_of_monic_of_roots_card_eq` in Mathlib as a more general fact (not certified)): Let R be a commutative integral domain, q a positive integer, and ξ a primitive q-th root of unity in R. In the polynomial ring R[X], the polynomial X^q − 1 is the product of the linear factors X − ξ^a for a = 0, …, q − 1.
- [`split_of_units`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/CommutativeAlgebra/CohomologyPuncturedAffineLine.lean#L200) (a full statement; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let A be a nontrivial commutative ring, q a positive integer, and ζ an element of A with ζ^q = 1. If ζ^i − ζ^j is a unit whenever 0 ≤ i, j < q and i ≠ j, then in A[X] the polynomial X^q − 1 is the product of the factors X − ζ^a for a = 0, …, q − 1.
- Lemmas that a proof could use (1): [`cyclotomic_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IsUnitOneSubPow.lean#L67). Descriptions are in the pack.

**A5:** For any function f: {0, 1}^n -> F over a field F, there exists a unique multilinear polynomial f_hat in F[X_1, ..., X_n] (of degree at most 1 in each variable) such that f_hat(x) = f(x) for all x in {0, 1}^n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_poly_dual_sum_monomial_smul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/EqZeroOfEvalGridEqZeroOfTotalDegreeLe.lean#L79). Descriptions are in the pack.

### Error-correcting codes

**B1:** For a code of length n, size q^k over an alphabet of size q and minimum distance d, d <= n - k + 1 (Singleton bound).

Answer: no match found.

**B2:** A Reed-Solomon code of length n and dimension k <= n over a finite field F_q, obtained by evaluating polynomials of degree less than k at n distinct points, is an [n, k, n - k + 1] linear code.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`inj_of_range`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/MainFinal.lean#L687). Descriptions are in the pack.

**B3:** A code with minimum Hamming distance d can uniquely correct up to floor((d - 1) / 2) errors, and no more in the worst case.

Answer: no match found.

**B4:** For a code of length n, relative distance d/n and radius e < n(1 - sqrt(1 - d/n)), the Johnson bound limits the list size to polynomial in n, typically at most q*n^2.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The alphabet size q is never introduced. The conclusion is hedged with "typically", so the list-size bound is not actually asserted and cannot be checked; the Johnson bound gives a definite bound (at most q·d·n ≤ q·n²) for every such radius. A precise statement, proposed by a model: Let C ⊆ [q]^n be a code with minimum distance d and δ = d/n. For every e < n(1 − sqrt(1 − δ)), and more generally for e < n·J_q(δ) with J_q(δ) = (1 − 1/q)(1 − sqrt(1 − qδ/(q−1))), every Hamming ball of radius e contains at most q·d·n ≤ q·n² codewords of C. Not yet confirmed by a person of the field.

**B5:** For RS[F_q,L,k] with rate rho and delta < 1 - sqrt(rho), if an affine line has more than a(delta,rho)*|L|^2/(q*epsilon) points within distance delta of V, then all points are within delta of V (correlated agreement); the constant depends on delta, rho.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The threshold a(δ,ρ)|L|^2/(qε) uses an undefined, unconstrained ε and has the wrong form. The theorem requires more than a·|L|^2 points on the line (equivalently, probability over z greater than ε = a·|L|^2/q). With ε free, the threshold can be made smaller than 1, and the claim then fails. The statement also blurs the conclusion: correlated agreement is that the generators agree with codewords on a common set of density ≥ 1−δ, which is stronger than every point being δ-close. A precise statement, proposed by a model: Let V = RS[F_q, L, k] with rate ρ = k/|L| and 0 < δ < 1 − √ρ, and let ε = a(δ,ρ)·|L|^2/q, where a depends only on δ and ρ (through η = 1 − √ρ − δ). If u0, u1 ∈ F_q^L satisfy Pr_{z∈F_q}[Δ(u0 + z·u1, V) ≤ δ] > ε, then there exist v0, v1 ∈ V and a set S ⊆ L with |S| ≥ (1−δ)|L| such that u0 and u1 agree with v0 and v1 on S. In particular, every point u0 + z·u1 of the line is within δ of V. Not yet confirmed by a person of the field.

### Elliptic curves and pairings

**C1:** For an elliptic curve E defined over a finite field F_q, the number of F_q-rational points #E(F_q) satisfies |#E(F_q) - (q + 1)| <= 2 * sqrt(q).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`card_zsmul_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/ArithmeticGeometry/AbelianVarieties/KernelCard.lean#L183). Descriptions are in the pack.

**C2:** For an elliptic curve E over a finite field F_q, the group E(F_q) of F_q-rational points is isomorphic to Z/n_1 Z x Z/n_2 Z for some positive integers n_1 and n_2 with n_1 dividing n_2.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`card_torsion_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/ArithmeticGeometry/AbelianVarieties/IsogenyFrobenius.lean#L140), [`card_zsmul_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/ArithmeticGeometry/AbelianVarieties/KernelCard.lean#L183), [`finite_torsionBy_natCast`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/ArithmeticGeometry/AbelianVarieties/Supersingular.lean#L28). Descriptions are in the pack.

**C3:** For an elliptic curve E over a field K and an integer n coprime to char(K), the Weil pairing e_n: E[n] x E[n] -> mu_n is bilinear, alternating (e_n(P, P) = 1), non-degenerate, and Galois-equivariant.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`eq_of_pairing`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsFiniteExtensionGaloisEquivariantLabelsStatement.lean#L769), [`exists_basis_of_pairing`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ModuliProofs/PrincipalPolarisationVolumeFormSymmetricAmple.lean#L131), [`exists_level`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/TensorDegDataUnitaryTypeStatement.lean#L200). Descriptions are in the pack.

**C4:** For r | #E(F_q) and r | q^k - 1 with r prime to q, the reduced Tate pairing E(F_{q^k})[r] x E(F_{q^k})/rE(F_{q^k}) -> F_{q^k}^*/(F_{q^k}^*)^r is bilinear and non-degenerate. Raising to (q^k - 1)/r gives mu_r.

Answer: no match found.

**C5:** For a prime r != char with r | #E(F_q), E[r] is contained in E(F_{q^k}) iff r | q^k - 1 (r^2 may need to divide #E(F_{q^k})) and r does not divide q - 1.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The condition r ∤ q − 1 is a hypothesis of the Balasubramanian–Koblitz theorem, but the statement puts it inside the 'iff' as a necessary condition. That is false whenever r | q − 1 and E[r] is already rational over the base field. The parenthetical '(r^2 may need to divide …)' is also vague and is not part of any precise claim. A precise statement, proposed by a model: Let E/F_q be an elliptic curve and r a prime with r ∤ q, r | #E(F_q), and r ∤ q − 1 (Balasubramanian–Koblitz). Then for every k ≥ 1, E[r] ⊆ E(F_{q^k}) if and only if r | q^k − 1, that is, if and only if the embedding degree of r divides k. Not yet confirmed by a person of the field.

### Interactive proofs and commitments

**D1:** In the sum-check protocol for a v-variate polynomial g over F_q of individual degree at most d, if the claimed sum is incorrect, a cheating prover convinces the verifier with probability at most v * d / q.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_eval_ne_zero_of_totalDegree_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/CMDeterminantIdeals/CMIdealValuations/LargeResidueExtensionLemma.lean#L30). Descriptions are in the pack.

**D3:** For a polynomial P in F_q[X] of degree at most t - 1 with P(0) = s, any t evaluations at distinct nonzero points uniquely determine s, whereas any t - 1 evaluations are statistically independent of s.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The secrecy claim needs P to be chosen uniformly at random among polynomials of degree at most t-1 with P(0)=s, i.e. a_1,...,a_{t-1} uniform and independent of s. As written, P can be any such polynomial, and then t-1 evaluations can reveal s. A precise statement, proposed by a model: Let q > t and let s ∈ F_q. Let P(X) = s + a_1X + ... + a_{t-1}X^{t-1}, where a_1,...,a_{t-1} are independent and uniform in F_q (independent of s). Then any t evaluations of P at distinct nonzero points determine s by Lagrange interpolation, while for any fixed t-1 distinct nonzero points the joint distribution of the evaluations is uniform on F_q^{t-1} and hence independent of s. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (5): [`aeval_surjective`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/UnramifiedIntegersTensorEqLetterwiseProductAinf.lean#L41), [`bwp_eval_eq_lagrange`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LatAll.lean#L65), [`card_le_natDegree_of_eval_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/LocDensFFIn.lean#L57), [`interpN`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/WeightedL2BoundedMul.lean#L28) and 1 more. Descriptions are in the pack.

**D4:** For a public-coin interactive proof system with soundness error epsilon, repeating the protocol k times in parallel reduces the soundness error to epsilon^k.

Answer: no match found.

**D5:** For a polynomial P in F_q[X] and a point z in F_q, P(z) = y if and only if there exists a polynomial Q in F_q[X] of degree at most deg(P) - 1 such that P(X) - y = Q(X) * (X - z).

Answer: a special case.

- [`chk_div`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DChKer.lean#L66) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `Polynomial.sub_dvd_eval_sub` in Mathlib as a more general fact (not certified)): Let A be a commutative ring, E an associative unital A-algebra, x an element of E, and p a polynomial in A[X]. In the tensor product A[X] ⊗ₐ E there exists an element Q such that p ⊗ 1 − 1 ⊗ p(x) = Q(X ⊗ 1 − 1 ⊗ x).
- Lemmas that a proof could use (2): [`polyFac`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/AdelicDilations/IsExtAtOfDiff.lean#L43), [`std_decomp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/EtaleCohomology/CohomologicalPurity/FinLeafHens.lean#L578). Descriptions are in the pack.

### Probability and number theory

**E1:** When m balls are thrown uniformly and independently into N bins, the probability that at least two balls land in the same bin is at most m * (m - 1) / (2 * N) and at least 1 - exp(-m * (m - 1) / (2 * N)).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`card_injective_fin_le_factorial`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/FlagUnipotentLattices/MinkowskiFactorialBounds/DetMulEqSumProdMulDetSubmatrix.lean#L422). Descriptions are in the pack.

**E2:** For any countable collection of events A_1, A_2, ... in a probability space, the probability of their union satisfies Pr(union_i A_i) <= sum_i Pr(A_i).

Answer: a special case.

- [`lintegral_biUnion_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CountTypedOfVolumeStep.lean#L1331) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `MeasureTheory.lintegral_iUnion_le` (a proof compiled)): Let μ be a measure on a measurable space α, let s be a finite subset of an index set ι, let (Aᵢ)ᵢ∈ι be a family of subsets of α, and let f be an extended nonnegative real-valued function on α. The lower Lebesgue integral of f over the union of the Aᵢ for i in s is at most the sum of its lower Lebesgue integrals over those sets.
- Lemmas that a proof could use (4): [`encard_biUnion_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/OrbitLimits/PComponentsGenericCount.lean#L47), [`kapPiPf_sum_biUnion_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/KapPiPf.lean#L145), [`tail_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalVolumeRankOneIsotropic.lean#L233), [`tsum_lint`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/RealQuadraticFormLemma.lean#L26). Descriptions are in the pack.

**E4:** For pairwise coprime positive integers n_1, ..., n_k, the ring Z / (n_1 * ... * n_k)Z is isomorphic to the direct product (Z / n_1 Z) x ... x (Z / n_k Z).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`chineseRemainder_fst_snd_eq_castHom`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/SiegelFixedPoints/TwistColumnZero.lean#L831), [`crt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoTameRelationProjected.lean#L239), [`crt_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/FerreroWashingtonIndex/ToKOf.lean#L1287), [`eq_mul_sup`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UnitaryExistence/LevelGoodAndHalfEqPrimeProductStatement.lean#L95) and 2 more. Descriptions are in the pack.

**E5:** For any positive integer n and any integer a coprime to n, a^phi(n) = 1 (mod n), where phi(n) is Euler's totient function.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (3): [`exists_inv_exp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsInvExp.lean#L128), [`isUnit_of_isCoprime`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/DirichletCharFiniteFourierTransformProperties.lean#L58), [`pow_tot`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SymplecticGSp4/DirGPowOne.lean#L82). Descriptions are in the pack.

### Fast fourier transform

**R1:** The NTT evaluates a polynomial of degree < n at the n-th roots of unity in O(n log n) field operations when n | q - 1.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The O(n log n) Cooley–Tukey/NTT bound, as stated in Cormen et al., needs n to be a power of 2 (or at least smooth). For an arbitrary n dividing q−1, for example a large prime n, no such bound follows from the standard algorithm. Also, the field (F_q with q a prime power) is never introduced. A precise statement, proposed by a model: Let F_q be a finite field and let n be a power of 2 with n | q − 1, so that F_q contains a primitive n-th root of unity ω. Then the NTT (radix-2 Cooley–Tukey FFT over F_q) evaluates any polynomial of degree < n at the points 1, ω, …, ω^{n−1} using O(n log n) field operations. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`exact_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/DistributionApply.lean#L262), [`orth`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/DistributionApply.lean#L233). Descriptions are in the pack.

### Schwartz-zippel for polynomial identity

**R2:** If two distinct polynomials of degree <= d are equal at a random point of F, this happens with probability at most d/|F|, which underlies PLONK and KZG checks.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`card_le_natDegree_of_eval_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/LocDensFFIn.lean#L57), [`card_roots_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/EtaleCohomology/DivisorCycles/GoalHolds.lean#L801), [`finite_and_ncard_le_of_eval_eq_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/CuspDiscreteDecompositionOfDecay.lean#L479), [`finite_and_ncard_le_of_fibres_roots`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/CuspDiscreteDecompositionOfDecay.lean#L491). Descriptions are in the pack.

### Kzg commitment security

**R3:** KZG binding follows from the q-strong Diffie-Hellman assumption in a pairing group; opening is verified by e(C - yG, H) = e(W, tH - zH).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never defines its symbols: the commitment C, the evaluation point z, the value y, the witness W, the generators G and H, and the trapdoor t (only tH is public). It also does not say which binding is meant, nor that the q-SDH bound must be at least the degree of the committed polynomials. The pairing equation itself is the correct KZG check. A precise statement, proposed by a model: Let e: G1×G2→GT be a bilinear pairing with generators G, H and a structured reference string {t^iG} for i ≤ q, together with tH, for a secret t. Commit to f with deg f ≤ q as C = f(t)G; to open at z with y = f(z), give W = ((f(t)−y)/(t−z))G, which the verifier accepts iff e(C − yG, H) = e(W, tH − zH). Evaluation binding (no two valid openings of one C at the same z to different y) holds under the q-strong Diffie–Hellman assumption, and polynomial binding holds under discrete log (which q-SDH implies). Not yet confirmed by a person of the field.

### Fiat-shamir transform

**R4:** Fiat-Shamir turns a public-coin interactive proof into a non-interactive argument that is sound in the random oracle model.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. Fiat-Shamir does not make every public-coin interactive proof sound in the random oracle model. It works for constant-round protocols with negligible soundness error, or more generally for protocols that are round-by-round (state-restoration) sound. For many-round protocols with large per-round soundness error, a cheating prover can recompute hash outputs round by round until each challenge is one it can answer. A precise statement, proposed by a model: If a public-coin interactive proof has a constant number of rounds and negligible soundness error, or more generally is round-by-round (state-restoration) sound, then the Fiat-Shamir transform, which replaces each verifier challenge by a random-oracle hash of the transcript so far, yields a non-interactive argument. That argument is sound against cheating provers making polynomially many random-oracle queries. Not yet confirmed by a person of the field.

### Fri low-degree testing

**R5:** FRI folding halves the degree each round, and a function far from RS is accepted with probability bounded using proximity gaps.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement gives no quantities: it does not say what "far" means (a relative Hamming distance δ compared with which threshold) or what the acceptance-probability bound is. "Bounded using proximity gaps" names a proof technique, not a conclusion that can be checked. It also joins two facts, the degree halving under folding and the soundness bound. A precise statement, proposed by a model: Let RS[F,L,ρ] be the Reed–Solomon code on a smooth multiplicative coset L ⊂ F with |L| = n and rate ρ. If f: L → F has relative Hamming distance δ from the code, with δ < 1 − √ρ (or below the unique-decoding radius in the original analysis), then the FRI verifier with log(1/ρ)-bounded rounds of 2-to-1 folding and t query repetitions accepts with probability at most ε_fold + (1 − δ)^t. Here ε_fold is the proximity-gap error of Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, which is O(n/|F|) in the unique-decoding regime and poly(n, 1/η)/|F| for δ ≤ 1 − √ρ − η. Each folding round maps a polynomial of degree < d to one of degree < d/2 on a domain of half the size. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`finite_and_ncard_le_of_fibres_roots`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/CuspDiscreteDecompositionOfDecay.lean#L491). Descriptions are in the pack.
