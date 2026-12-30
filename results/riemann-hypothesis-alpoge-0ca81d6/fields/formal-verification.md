# What the proof holds for formal verification and computer arithmetic

**In short:** Of the 30 facts on this list, the proof holds a full statement for 1 and a special case for 5. For 7 it holds only general lemmas, and for 17 no match was found. Of the published results the proof relies on, both models name none that the field uses. The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | The models agree, or the pair was judged against the Lean statement | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 5 | 8 |
| only a lemma that a proof of it could use | 7 | 15 |
| no match found | 17 | 6 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Floating-point arithmetic | 5 | 0 | 0 | 1 | 4 |
| Modular arithmetic | 6 | 1 | 3 | 1 | 1 |
| Integer and bit-vector arithmetic | 5 | 0 | 1 | 1 | 3 |
| Decision procedures for arithmetic | 5 | 0 | 1 | 2 | 2 |
| Foundations of formal verification | 4 | 0 | 0 | 0 | 4 |
| Floating-point error analysis | 1 | 0 | 0 | 0 | 1 |
| Correct rounding of division | 1 | 0 | 0 | 1 | 0 |
| Table maker's dilemma | 1 | 0 | 0 | 1 | 0 |
| Bit-vector decidability | 1 | 0 | 0 | 0 | 1 |
| Simplex and branch-and-bound | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/formal-verification.needs.json` and `packs/formal-verification.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+formal-verification%3A+); the form asks for the same three things.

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

One of the two models named 9 more; they are in `packs/formal-verification.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| B2 | [`fermat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaussSumFiltrations/ExistsHilbertModularFormCongrOne.lean#L905) | full statement | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |
| B1 | [`crt_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/FerreroWashingtonIndex/ToKOf.lean#L1287) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |
| B1 | [`exists_common`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/IsobaricBaseChange/IntegralCoefficientBaseChange/UnitaryBaseChangeCharacters/UnitaryBaseChangeLemmas/FiniteRefSign.lean#L57) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `Ideal.exists_forall_sub_mem_ideal` in Mathlib as a more general fact (not certified) | yes |
| B1 | [`exists_unit_three`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/OfCharFrame.lean#L34) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |
| B1 | [`tm_surj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoNormRelationTamePrime.lean#L1410) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks; a model names `ZMod.chineseRemainder` in Mathlib as a more general fact (not certified) | yes |
| B1 | [`wDvdQS_crt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/CyclotomicBounds/RootsOfUnity/NuRecord.lean#L158) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `ZMod.chineseRemainder` (a proof compiled) | no |
| B4 | [`exists_root_lift_of_ker_sq_eq_bot`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UnramifiedDepth/ExistsLiftPrincipallyPolarisedAbelianSquareZeroStatement.lean#L351) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | no |
| B6 | [`add_gcd_nsmul_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/DepthOfSumBound.lean#L327) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `Nat.gcd_eq_gcd_ab` (a proof compiled) | yes |
| B6 | [`bezout`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/GenModelEqGenericFibre.lean#L310) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `Nat.gcd_eq_gcd_ab` (a proof compiled) | yes |
| B6 | [`bezout`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/PAdicWittLattices/ExistsDeeperNormalLevel.lean#L70) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `Nat.gcd_eq_gcd_ab` (a proof compiled) | yes |
| C1 | [`emod_toNat_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/HeckeNormGamma1PrimePowInvariant.lean#L61) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `Int.emod_lt_of_pos` (a proof compiled) | yes |
| C1 | [`emod_toNat_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsIndependentFrobSolutionsCrisProof.lean#L456) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `Int.emod_lt_of_pos` (a proof compiled) | yes |
| C1 | [`fdiv_spec`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CuspFormEvaluations/RunWeightDom.lean#L35) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `Int.ediv_emod_unique` (a proof compiled) | yes |
| C1 | [`nat_frac`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/AdmissibleWeightedDataMonoCoef.lean#L449) | special case | stronger models, against the Lean statement and its conditions | in the base library: follows in a few lines from `ZMod.intCast_eq_iff` (a proof compiled) | yes |
| D4 | [`fm_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GordanIntegerMultiple/ExistsIntMultiple.lean#L88) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |
| D4 | [`fm_scalarR`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L55) | special case | stronger models, against the Lean statement and its conditions | not found in the base library by the checks | yes |

## Every fact on the list

### Floating-point arithmetic

**A1:** Sterbenz lemma: If x and y are floating-point numbers of the same sign in a radix-beta system with y/2 <= x <= 2y, then x - y is exactly representable as a floating-point number with no rounding error.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement leaves out the hypothesis that the format has gradual underflow (subnormal numbers) or an unbounded exponent range. Without it, x - y can fall below the smallest normal number and then is not representable. A precise statement, proposed by a model: In a radix-beta floating-point system with subnormal numbers (gradual underflow), or with unbounded exponent range, if x and y are floating-point numbers with y/2 <= x <= 2y, then x - y is exactly representable, so the computed subtraction incurs no rounding error. Not yet confirmed by a person of the field.

**A2:** For any real number x in the normal range of a radix-beta, precision-p floating-point format, the rounded value fl(x) satisfies fl(x) = x(1 + delta) where |delta| <= u, with unit roundoff u = (1/2) beta^(1-p) for round-to-nearest.

Answer: no match found.

**A3:** For any two floating-point numbers a and b in a radix-2 format with round-to-nearest-even, if s = fl(a + b), a' = fl(s - b), b' = fl(s - a'), da = fl(a - a'), db = fl(b - b'), and e = fl(da + db), then s + e = a + b exactly, provided no overflow occurs.

Answer: no match found.

**A4:** For radix-2 floats a, b, if no overflow occurs and the exponent of a*b is at least e_min + p - 1 (no underflow of the error term), then a*b - fl(a*b) is a floating-point number, so y exists with x + y = a*b.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The hypothesis has to bound e_a + e_b, the sum of the operands' exponents, below by e_min + p - 1. A bound on the exponent of the product a*b is weaker, since that exponent can be e_a + e_b + 1. Under the weaker bound the error can fall below the smallest subnormal. The symbol x is also never defined; it is presumably fl(a*b). A precise statement, proposed by a model: Let a, b be radix-2, precision-p floating-point numbers with exponents e_a, e_b, and let x = RN(a*b) (or any faithful rounding). If no overflow occurs and e_a + e_b >= e_min + p - 1, then y = a*b - x is a floating-point number, so a*b = x + y exactly. Not yet confirmed by a person of the field.

**A5:** For any real numbers x and y with x <= y, and any directed or round-to-nearest floating-point rounding mode rnd, rnd(x) <= rnd(y).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`core_floor`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TensorOfPairLift.lean#L191). Descriptions are in the pack.

### Modular arithmetic

**B1:** Chinese remainder theorem: If n_1, ..., n_k are pairwise coprime positive integers, then for any integers a_1, ..., a_k, the system of congruences x = a_i (mod n_i) for i = 1, ..., k has a unique solution modulo N = n_1 * ... * n_k.

Answer: a special case.

- [`crt_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/FerreroWashingtonIndex/ToKOf.lean#L1287) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let a and b be coprime natural numbers, and let x be a residue class modulo ab. The Chinese remainder isomorphism sends x to the pair consisting of its reductions modulo a and modulo b, in that order.
- [`exists_common`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/IsobaricBaseChange/IntegralCoefficientBaseChange/UnitaryBaseChangeCharacters/UnitaryBaseChangeLemmas/FiniteRefSign.lean#L57) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `Ideal.exists_forall_sub_mem_ideal` in Mathlib as a more general fact (not certified)): Let I be a finite index set, A and Rᵢ commutative rings, and φᵢ: A → Rᵢ surjective ring homomorphisms for i in I. If the elements qᵢ of A are pairwise coprime and φᵢ(qᵢ) = 0 for each i, then for every family of elements zᵢ in Rᵢ there exists f in A such that φᵢ(f) = zᵢ for every i.
- [`exists_unit_three`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/OfCharFrame.lean#L34) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let a, b, and c be positive, pairwise coprime integers, and let x, y, and z be natural numbers coprime to a, b, and c, respectively. Then there is a unit u in the ring of integers modulo abc whose least nonnegative representative is congruent to x modulo a, to y modulo b, and to z modulo c.
- [`tm_surj`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoNormRelationTamePrime.lean#L1410) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks; a model names `ZMod.chineseRemainder` in Mathlib as a more general fact (not certified)): Let Q, p, and M be natural numbers with Q = pM, with p and M coprime and both dividing Q. For any residue class a modulo p and any residue class b modulo M, there exists a residue class c modulo Q whose reductions modulo p and M are a and b, respectively.
- [`wDvdQS_crt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/CyclotomicBounds/RootsOfUnity/NuRecord.lean#L158) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `ZMod.chineseRemainder` (a proof compiled)): Let N, A, B, and y be natural numbers with N = AB ≠ 0, with A and B coprime, and with y coprime to B. Then there is a unit modulo N whose least nonnegative representative is congruent to 1 modulo A and to y modulo B.
- Lemmas that a proof could use (3): [`chineseRemainder_fst_snd_eq_castHom`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/SiegelFixedPoints/TwistColumnZero.lean#L831), [`crt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoTameRelationProjected.lean#L239), [`sc1`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiDist.lean#L66). Descriptions are in the pack.

**B2:** Fermat's little theorem: If p is a prime number and a is an integer not divisible by p, then a^(p-1) = 1 (mod p).

Answer: a full statement.

- [`fermat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaussSumFiltrations/ExistsHilbertModularFormCongrOne.lean#L905) (a full statement; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let p be a prime number and r a rational number with p-adic absolute value 1. Then the p-adic absolute value of r^(p − 1) − 1 is at most 1/p.
- Lemmas that a proof could use (2): [`unit_of_not_dvd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CoefPosEqZero.lean#L78), [`zmod_pow_mul_eq_pow_mul_mod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/StickelbergerTheorem/ImportsAlt.lean#L32). Descriptions are in the pack.

**B3:** Euler's theorem: If n is a positive integer and a is an integer coprime to n, then a^phi(n) = 1 (mod n), where phi(n) is Euler's totient function.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`pp_arith`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/LevelLetterCocycles/PlaceLabelTeichmuller.lean#L485). Descriptions are in the pack.

**B4:** If f(r) = 0 (mod p^k) and f'(r) != 0 (mod p), k >= 1, then there is a unique s mod p^(k+1) with s = r (mod p^k) and f(s) = 0 (mod p^(k+1)); s = r - f(r)/f'(r).

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what f is; Hensel's lemma needs f to be a polynomial with integer (or p-adic integer) coefficients. It also leaves f(r)/f'(r) undefined: ordinary division usually does not give an integer (e.g. p=7, f=x^2-2, r=3 gives 7/6), so it must mean multiplication by an inverse of f'(r) modulo p^(k+1) (or modulo p). A precise statement, proposed by a model: Let f be a polynomial with integer coefficients, p a prime and k >= 1. If f(r) ≡ 0 (mod p^k) and f'(r) ≢ 0 (mod p), then there is a unique s mod p^(k+1) with s ≡ r (mod p^k) and f(s) ≡ 0 (mod p^(k+1)). It is given by s ≡ r - f(r)·u (mod p^(k+1)), where u is any integer with u·f'(r) ≡ 1 (mod p). Not yet confirmed by a person of the field.

- [`exists_root_lift_of_ker_sq_eq_bot`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UnramifiedDepth/ExistsLiftPrincipallyPolarisedAbelianSquareZeroStatement.lean#L351) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let π: R′ → R be a surjective homomorphism of commutative rings whose kernel has square zero, and let f be a polynomial with integer coefficients. If z ∈ R is a root of f and f′(z) is a unit in R, then there is a root z′ ∈ R′ of f with π(z′) = z.
- Lemmas that a proof could use (6): [`gram_limit`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/UnramifiedDepth/ExistsCompatibleBasis.lean#L1517), [`hens_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/TheoremsMuLinked/GaloisRepresentationTypes/MapRingHomSingleMulPartialCharpoly.lean#L118), [`hensel`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/DualLattices/EmbeddingSeparatingGroup.lean#L274), [`hensel_of_complete`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/IwahoriEigenvaluesOfNewton.lean#L25) and 2 more. Descriptions are in the pack.

**B5:** If R > N > 0 with gcd(R, N) = 1 and N' = -N^(-1) mod R, then for any integer T with 0 <= T < R * N, the value m = (T mod R) * N' mod R satisfies that t = (T + m * N) / R is an integer with 0 <= t < 2N and t = T * R^(-1) (mod N).

Answer: no match found.

**B6:** For any two integers a and b, not both zero, there exist integers x and y such that a*x + b*y = gcd(a, b).

Answer: a special case.

- [`add_gcd_nsmul_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/DepthOfSumBound.lean#L327) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `Nat.gcd_eq_gcd_ab` (a proof compiled)): Let A be an abelian group, let z and w be elements of A, and let k and k′ be natural numbers. If a and b are the Bézout coefficients returned by the extended Euclidean algorithm for k and k′, then z + gcd(k, k′)·w = (z + (ka)·w) + (k′b)·w.
- [`bezout`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/GenModelEqGenericFibre.lean#L310) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `Nat.gcd_eq_gcd_ab` (a proof compiled)): Let N and P be coprime natural numbers, and let a and b be the integer Bézout coefficients produced by the extended Euclidean algorithm for N and P. Then Na + Pb = 1.
- [`bezout`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/PAdicWittLattices/ExistsDeeperNormalLevel.lean#L70) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `Nat.gcd_eq_gcd_ab` (a proof compiled)): Let a and b be coprime natural numbers, and let x and y be the integer coefficients returned by the extended Euclidean algorithm for a and b, respectively. Then ax + by = 1.
- Lemmas that a proof could use (2): [`exists_of_mem_sup`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsDeRhamFrameLimitLatticeBreuilKisinTowerStatement.lean#L831), [`of_gcd_ne_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HeightKernels/AssemblySympl.lean#L361). Descriptions are in the pack.

### Integer and bit-vector arithmetic

**C1:** For any integers a and b with b != 0, there exist unique integers q and r such that a = b*q + r and 0 <= r < |b|.

Answer: a special case.

- [`emod_toNat_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/HeckeNormGamma1PrimePowInvariant.lean#L61) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `Int.emod_lt_of_pos` (a proof compiled)): Let x be an integer and l a positive natural number. The remainder of x modulo l, regarded as a natural number, is strictly less than l.
- [`emod_toNat_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsIndependentFrobSolutionsCrisProof.lean#L456) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `Int.emod_lt_of_pos` (a proof compiled)): Let h be a positive natural number and k an integer. The Euclidean remainder of k upon division by h, regarded as a natural number, is strictly less than h.
- [`fdiv_spec`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CuspFormEvaluations/RunWeightDom.lean#L35) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `Int.ediv_emod_unique` (a proof compiled)): Let x, y, and T′ be integers with T′ > 0 and y = ⌊x/T′⌋. Then there exists an integer ρ such that 0 ≤ ρ < T′ and x = T′y + ρ.
- [`nat_frac`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/AdmissibleWeightedDataMonoCoef.lean#L449) (a special case; stronger models, against the Lean statement and its conditions; in the base library: follows in a few lines from `ZMod.intCast_eq_iff` (a proof compiled)): Let a and M be natural numbers with M nonzero, and let r be the least nonnegative residue of a modulo M. Then there exists an integer j such that a/M = r/M + j as rational numbers.
- Lemmas that a proof could use (4): [`bk_shift`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GrowthBounds/WittFrameLocaliserOrders.lean#L3658), [`divmod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/Columns/BaseLemmas.lean#L63), [`emod_at`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsIndependentFrobSolutionsCrisProof.lean#L491), [`toNat_emod_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/HeckeUOperatorExplicitCommDiamondOperatorOfMatrix.lean#L116). Descriptions are in the pack.

**C2:** In an n-bit two's complement system, a bit vector (b_(n-1), ..., b_0) represents the integer -b_(n-1) * 2^(n-1) + sum_{i=0}^{n-2} b_i * 2^i, which uniquely covers the range [-2^(n-1), 2^(n-1) - 1].

Answer: no match found.

**C3:** For any n-bit two's complement x, including -2^(n-1), -x = not(x) + 1 modulo 2^n.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`natCast_sub_eq_neg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/NonzeroSquaresSumEquivIcoModFour.lean#L15), [`val_modEq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CharacterLevelBounds/AbLevel.lean#L12). Descriptions are in the pack.

**C4:** For two n-bit two's complement integers x and y, their sum x + y overflows the range [-2^(n-1), 2^(n-1) - 1] if and only if the carry into the sign bit differs from the carry out of the sign bit.

Answer: no match found.

**C5:** Extending an n-bit two's complement integer (b_(n-1), ..., b_0) to m > n bits by replicating the sign bit b_(n-1) into positions n through m-1 preserves its represented integer value.

Answer: no match found.

### Decision procedures for arithmetic

**D1:** The first-order theory of the integers with addition and equality (Presburger arithmetic) is decidable and admits quantifier elimination in the language extended with divisibility predicates.

Answer: no match found.

**D2:** The first-order theory of the real numbers with addition, multiplication, and order is decidable and admits quantifier elimination.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`fm_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GordanIntegerMultiple/ExistsIntMultiple.lean#L88), [`fm_scalarR`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L55). Descriptions are in the pack.

**D3:** For a matrix A in R^(m x n) and a vector b in R^m, the system A*x <= b has a solution x in R^n if and only if for every vector y in R^m with y >= 0 and y^T * A = 0, we have y^T * b >= 0.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (4): [`cone_orthant_fg`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L313), [`fm_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GordanIntegerMultiple/ExistsIntMultiple.lean#L88), [`fm_scalarR`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L55), [`seg_mem_cone`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/ConvexCones/VoronoiFanIsPolyhedral.lean#L642). Descriptions are in the pack.

**D4:** Fourier-Motzkin elimination: the system has a solution iff the system obtained by keeping the inequalities not involving x and adding all positive combinations of each lower-bound/upper-bound pair has a solution.

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what "the system" is or which domain it is solved over. Fourier-Motzkin holds only for linear inequalities over the reals or rationals; over the integers 2x ≥ 1, 2x ≤ 1 eliminates to the true 1 ≤ 1 yet has no solution. It also says "all positive combinations" where it means the specific nonnegative combination of each lower/upper pair that cancels x. A precise statement, proposed by a model: Let S be a finite system of linear inequalities over the reals (or rationals) in variables x, y1, …, yn. Write each inequality containing x as a lower bound L_i(y) ≤ x or an upper bound x ≤ U_j(y), with the same strictness carried through. Then S has a solution iff the system S' has a solution in y, where S' consists of the inequalities of S not containing x together with L_i(y) ≤ U_j(y) for every pair (i, j); this L_i ≤ U_j is the x-cancelling nonnegative combination of the pair, and it is strict if either bound is strict. Not yet confirmed by a person of the field.

- [`fm_scalar`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GordanIntegerMultiple/ExistsIntMultiple.lean#L88) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let P be a finite subset of a set κ, and let u and c be rational-valued functions on κ. There exists a rational number t such that u(p) + c(p)t ≥ 0 for every p in P if and only if u(p) ≥ 0 whenever p is in P and c(p) = 0, and c(p)u(q) − c(q)u(p) ≥ 0 whenever p and q are in P with c(p) > 0 > c(q).
- [`fm_scalarR`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/MinkowskiWeylOrthantConeIntegralConstraints.lean#L55) (a special case; stronger models, against the Lean statement and its conditions; not found in the base library by the checks): Let P be a finite subset of a set κ, and let u and c be real-valued functions on κ. There exists a real number t such that u(p) + c(p)t ≥ 0 for every p in P if and only if u(p) ≥ 0 whenever p is in P and c(p) = 0, and c(p)u(q) − c(q)u(p) ≥ 0 for all p, q in P with c(p) > 0 and c(q) < 0.

**D5:** Nelson-Oppen: if T1 and T2 have disjoint signatures, are stably infinite, and have decidable quantifier-free satisfiability, then so does T1 U T2.

Answer: no match found.

### Foundations of formal verification

**E1:** Every monotone function f on a complete lattice L has a least fixed point and a greatest fixed point, and the set of all fixed points of f forms a complete lattice.

Answer: no match found.

**E2:** If (A, <) is a well-founded relation and P is a predicate on A such that for all x in A, (for all y < x, P(y)) implies P(x), then P(x) holds for all x in A.

Answer: no match found.

**E3:** If a Hoare triple {P} C {Q} is derivable in the standard Hoare calculus for a while-language, then for every state s satisfying P, if the execution of command C from s terminates in state s', then s' satisfies Q.

Answer: no match found.

**E4:** If a clause C is derivable from a set of clauses S by the resolution rule, then every truth assignment that satisfies all clauses in S also satisfies C; in particular, if the empty clause is derivable, S is unsatisfiable.

Answer: no match found.

### Floating-point error analysis

**R1:** Rounding-error bounds for summation and dot products, e.g. |fl(sum)-sum| <= (n-1)u*sum|x_i|/(1-(n-1)u) via gamma_n = nu/(1-nu).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement names a topic ("bounds for summation and dot products, e.g. ...") rather than stating one theorem, and it bundles two facts together. It also omits the hypotheses: recursive summation in some order, the standard model fl(a op b) = (a op b)(1+δ) with |δ| ≤ u (no underflow or overflow), and (n-1)u < 1 (or nu < 1 for the dot product). The dot-product bound is mentioned but never stated. A precise statement, proposed by a model: Assume the standard floating-point model with unit roundoff u and no underflow or overflow, and let γ_k = ku/(1-ku) for ku < 1. Then recursive summation of x_1,…,x_n (in any order) with (n-1)u < 1 satisfies |fl(Σx_i) − Σx_i| ≤ γ_{n-1} Σ|x_i|. Likewise, if nu < 1, the computed dot product satisfies |fl(xᵀy) − xᵀy| ≤ γ_n Σ|x_i y_i|. Not yet confirmed by a person of the field.

### Correct rounding of division

**R2:** Correctly rounded division/square root via Newton-Raphson or FMA: if the reciprocal approximation is correct and the remainder is exact, the quotient rounds correctly.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check. It never says what a "correct" reciprocal approximation is (within half an ulp of 1/b?), it gives no accuracy requirement on the preliminary quotient, and it omits the rounding mode, the precision/radix setting and the no-overflow/underflow assumptions. It also bundles square root with division, but Markstein's theorem as recalled here concerns division and the square-root analogue is a separate result. A precise statement, proposed by a model: (Markstein; stated from memory.) In binary floating-point arithmetic of precision p with round-to-nearest and an FMA, let a and b be floating-point numbers with b ≠ 0, assume no overflow or underflow, let y be within half an ulp of 1/b (e.g. y = RN(1/b)), and let q be a faithful approximation of a/b (within one ulp). Then the remainder r = RN(a − bq) computed by an FMA is exact, and q' = RN(q + r·y) equals RN(a/b). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`bound_step`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalQuadraticDensityBoundNonzero.lean#L191), [`div_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTFinal.lean#L31). Descriptions are in the pack.

### Table maker's dilemma

**R3:** Rounding a function result correctly requires a finite worst-case precision bound for hardness-to-round cases.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement is too vague to check: it names no function, format, domain or rounding mode, and it does not say what "requires" means. It is also misleading, because correct rounding can be achieved without a known bound, for example with Ziv's multilevel strategy, which terminates for transcendental functions at non-exceptional inputs. What a finite worst-case bound actually gives you is a guaranteed, fixed-precision implementation. A precise statement, proposed by a model: Let f be an elementary function, say exp, log, sin or cos, evaluated on precision-p binary floating-point inputs in a given domain, excluding the finitely characterizable exact cases. By Lindemann-type transcendence results, there is a finite m (the hardest-to-round precision) such that no f(x) lies within relative distance 2^{-m} of a rounding breakpoint. Consequently, any approximation of f(x) with relative error below 2^{-m} determines the correctly rounded value of f(x). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exists_pos_lower`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/CompanionTheory/RealGroups/DiscreteSeries/DiscreteSeriesClassification/DiscreteSeriesExhaustion/L2Embedding.lean#L40). Descriptions are in the pack.

### Bit-vector decidability

**R4:** Quantifier-free fixed-width bit-vector arithmetic is decidable (NP-complete) by bit-blasting to SAT.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Decidability by bit-blasting is right, but the NP-complete claim holds only if bit-widths are encoded in unary, i.e. the formula size counts every bit. With the standard binary encoding of widths (as in SMT-LIB), bit-blasting can blow up exponentially and QF_BV is NEXPTIME-complete (Kovásznai–Fröhlich–Biere). A precise statement, proposed by a model: Satisfiability of quantifier-free fixed-width bit-vector formulas is decidable by bit-blasting (flattening) to propositional SAT. If bit-widths are encoded in unary, or bounded by a polynomial in the formula size, the problem is NP-complete. If widths are given in binary, it is NEXPTIME-complete. Not yet confirmed by a person of the field.

### Simplex and branch-and-bound

**R5:** Linear integer arithmetic satisfiability is NP-complete; simplex decides linear real arithmetic in the DPLL(T) framework.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement joins two unrelated facts: the NP-completeness of quantifier-free integer linear arithmetic, and the use of simplex as a theory solver for QF_LRA. It also does not say which fragment is meant. Full linear integer (Presburger) arithmetic with quantifiers is far harder than NP, and simplex decides only conjunctions of real linear constraints, with DPLL(T) handling the Boolean structure. A precise statement, proposed by a model: Satisfiability of quantifier-free linear integer arithmetic (equivalently, feasibility of a system of linear inequalities over the integers) is NP-complete. Separately, a simplex-based procedure decides satisfiability of conjunctions of linear constraints over the reals, and serves as the theory solver in DPLL(T) to decide quantifier-free linear real arithmetic (QF_LRA). Not yet confirmed by a person of the field.
