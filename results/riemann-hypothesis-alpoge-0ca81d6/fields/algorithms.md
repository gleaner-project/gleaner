# What the proof holds for algorithms and data structures

**In short:** Of the 30 facts on this list, the proof holds a full statement for 1 and a special case for 6. For 12 it holds only general lemmas, and for 11 no match was found. On its route, the proof relies on 1 published results that the field uses itself and 1 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 6 | 8 |
| only a lemma that a proof of it could use | 12 | 15 |
| no match found | 11 | 6 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Analysis of algorithms | 5 | 0 | 2 | 2 | 1 |
| Hashing and data structures | 5 | 0 | 0 | 3 | 2 |
| Randomised algorithms | 5 | 0 | 0 | 5 | 0 |
| Fast arithmetic | 5 | 1 | 1 | 1 | 2 |
| Graph algorithms | 5 | 0 | 1 | 0 | 4 |
| Linearity of expectation | 1 | 0 | 1 | 0 | 0 |
| Union bound | 1 | 0 | 1 | 0 | 0 |
| Amortized analysis doubling | 1 | 0 | 0 | 1 | 0 |
| Sorting lower bound | 1 | 0 | 0 | 0 | 1 |
| Primality testing | 1 | 0 | 0 | 0 | 1 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/algorithms.needs.json` and `packs/algorithms.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+algorithms%3A+); the form asks for the same three things.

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

- **A theorem of the proof:** [Dirichlet L-functions have no zeros with real part above one half](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Supplements/Kernels/MainTheorems.lean) [theorem on the main line of the proof]. The deterministic Miller primality test runs in polynomial time assuming GRH for Dirichlet L-functions, which gives small witnesses. In the proof: a theorem of the proof, 2 steps from the main theorem; its statement needs 1 definitions of the proof.

About objects the field works with, named by both models:

- **A theorem of the proof:** [Literature statements imply the every-character Dirichlet L-function nonvanishing statement, given VWin](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean) [theorem on the main line of the proof]. Miller's deterministic primality test and deterministic square-root and nonresidue-finding algorithms run in polynomial time assuming GRH for Dirichlet L-functions. In the proof: a theorem of the proof, 5 steps from the main theorem; its statement needs 5 definitions of the proof.

One of the two models named 14 more; they are in `packs/algorithms.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| D3 | [`fermat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaussSumFiltrations/ExistsHilbertModularFormCongrOne.lean#L905) | full statement | read against the Lean statement | not found in the base library by the checks | yes |
| A2 | [`log_factorial_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/MertensLogSum/LogFactorialEqSumLog.lean#L31) | special case | both models | in the base library: follows in a few lines from `Stirling.stirlingSeq'_antitone` (a proof compiled) | yes |
| A2 | [`log_factorial_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PieriBlockIdeals/PieriColumnMinors/CorollaryOfParamsSevenLinkageAlt.lean#L657) | special case | both models | not found in the base library by the checks | yes |
| A2 | [`log_factorial_le_stirling_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/SumPrimeLogDivPredLeLogAdd.lean#L120) | special case | both models | in the base library: follows in a few lines from `Stirling.stirlingSeq'_antitone` (a proof compiled) | yes |
| A2 | [`log_gamma_nat_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/BetaConjugateMeanLogAbsBoundOfTransport.lean#L634) | special case | both models | not found in the base library by the checks | yes |
| A3 | [`dA_sum_inv_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/MSqDiagA.lean#L157) | special case | both models | in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled) | no |
| A3 | [`harm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TruncatedPerronPsi.lean#L576) | special case | both models | in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled) | yes |
| A3 | [`harm_part`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PadicSubsetSums/StableGradedCounts/PropertyWOfEstimates.lean#L169) | special case | both models | in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled) | yes |
| A3 | [`harmonic_pred_le_one_add_log`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LogNormCoeffSubLeBlockSphereLogMean.lean#L20) | special case | both models | in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled) | yes |
| A3 | [`sum_inv_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GlobalSchurBounds/GlobalRankLatticeProofs/GenericFramesLetters.lean#L17) | special case | both models | in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled) | yes |
| A3 | [`sum_range_inv_succ_le_one_add_log`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/AdmissibleSchurLemma.lean#L293) | special case | both models | in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled) | yes |
| D2 | [`chineseRemainder_fst_snd_eq_castHom`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/SiegelFixedPoints/TwistColumnZero.lean#L831) | special case | both models | not found in the base library by the checks | yes |
| D2 | [`crt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoTameRelationProjected.lean#L239) | special case | both models | in the base library: follows in a few lines from `ZMod.chineseRemainder` (a proof compiled) | yes |
| D2 | [`exists_common`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/IsobaricBaseChange/IntegralCoefficientBaseChange/UnitaryBaseChangeCharacters/UnitaryBaseChangeLemmas/FiniteRefSign.lean#L57) | special case | both models | not found in the base library by the checks; a model names `Ideal.exists_forall_sub_mem_ideal` in Mathlib as a more general fact (not certified) | yes |
| D2 | [`exists_unit_crt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/CycGrp.lean#L133) | special case | both models | not found in the base library by the checks | yes |
| D2 | [`exists_unit_three`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/OfCharFrame.lean#L34) | special case | both models | not found in the base library by the checks | yes |
| D2 | [`sc1`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiDist.lean#L66) | special case | both models | not found in the base library by the checks | no |
| D3 | [`fermat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaussSumFiltrations/ThetaTranslateIntegralCongruentOneModPrime.lean#L341) | special case | both models | not found in the base library by the checks | yes |
| E5 | [`symm_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/CasimirAlgebra/TensorRelationsGL/PWallAlgA.lean#L232) | special case | read against the Lean statement | not found in the base library by the checks | yes |
| R1 | [`int_list`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/WordIntegralScaling.lean#L20) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | yes |
| R1 | [`integral_listSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/RegularisedPairingViaPhase.lean#L721) | special case | a stronger model, against the Lean statement | not found in the base library by the checks; a model names `List.sum_hom_rel` in Mathlib as a more general fact (not certified) | yes |
| R1 | [`integral_map_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CapelliUnderIntegral.lean#L32) | special case | a stronger model, against the Lean statement | in the base library: follows in a few lines from `MeasureTheory.integral_finsetSum` (a proof compiled) | no |
| R1 | [`integral_tsum_dom`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/RegularisedSiegelWeil/SingularNullSets/LCfRelA.lean#L102) | special case | a stronger model, against the Lean statement | not found in the base library by the checks; a model names `MeasureTheory.integral_tsum` in Mathlib as a more general fact (not certified) | yes |
| R2 | [`lintegral_biUnion_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CountTypedOfVolumeStep.lean#L1331) | special case | a stronger model, against the Lean statement | in the base library: follows in a few lines from `MeasureTheory.lintegral_iUnion_le` (a proof compiled) | yes |

## Every fact on the list

### Analysis of algorithms

**A1:** Master theorem: For constants a >= 1, b > 1, and a function f(n), if T(n) = a T(n/b) + f(n) for n > 1, then T(n) = Theta(n^(log_b(a))) if f(n) = O(n^(log_b(a) - epsilon)) for some epsilon > 0; T(n) = Theta(n^(log_b(a)) log n) if f(n) = Theta(n^(log_b(a))); and T(n) = Theta(f(n)) if f(n) = Omega(n^(log_b(a) + epsilon)) for some epsilon > 0 and a f(n/b) <= c f(n) for some c < 1 and sufficiently large n.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement omits hypotheses that CLRS states explicitly. It does not require f(n) to be asymptotically positive, and it gives no base case (T(n) = Theta(1), positive, for small n). Without these, for example f ≡ 0, a = b = 2, T(1) = 0 gives T ≡ 0, which is not Theta(n). It also leaves the meaning of n/b on integers unstated (floor or ceiling). A precise statement, proposed by a model: Let a >= 1 and b > 1 be constants, f(n) an asymptotically positive function, and T(n) defined on the nonnegative integers by T(n) = a T(n/b) + f(n), where n/b may be read as floor or ceiling, and T(n) = Theta(1) for sufficiently small n. Then: (1) if f(n) = O(n^(log_b a - epsilon)) for some epsilon > 0, T(n) = Theta(n^(log_b a)); (2) if f(n) = Theta(n^(log_b a)), T(n) = Theta(n^(log_b a) lg n); (3) if f(n) = Omega(n^(log_b a + epsilon)) for some epsilon > 0 and a f(n/b) <= c f(n) for some constant c < 1 and all sufficiently large n, T(n) = Theta(f(n)). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`mul_log_le_rpow_eventually_alt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GrowthBounds/TopChoiceBounds.lean#L1387). Descriptions are in the pack.

**A2:** Stirling's approximation: For all positive integers n, n! = sqrt(2 pi n) (n/e)^n (1 + Theta(1/n)), and in particular log(n!) = n log n - n log e + Theta(log n).

Answer: a special case.

- [`log_factorial_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/MertensLogSum/LogFactorialEqSumLog.lean#L31) (a special case; judged by both models; in the base library: follows in a few lines from `Stirling.stirlingSeq'_antitone` (a proof compiled)): For every natural number n at least 1, the natural logarithm of n factorial is at most n log n minus n plus 1 plus half of log n.
- [`log_factorial_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PieriBlockIdeals/PieriColumnMinors/CorollaryOfParamsSevenLinkageAlt.lean#L657) (a special case; judged by both models; not found in the base library by the checks): For every positive natural number n, the natural logarithm of n factorial is at most n log n minus n plus (log n)/2 plus 1, where log denotes the real natural logarithm.
- [`log_factorial_le_stirling_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/SumPrimeLogDivPredLeLogAdd.lean#L120) (a special case; judged by both models; in the base library: follows in a few lines from `Stirling.stirlingSeq'_antitone` (a proof compiled)): For every natural number n with n at least 1, the natural logarithm of n factorial is at most n times the logarithm of n, minus n, plus 1, plus half the logarithm of n.
- [`log_gamma_nat_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/BetaConjugateMeanLogAbsBoundOfTransport.lean#L634) (a special case; judged by both models; not found in the base library by the checks): For every natural number n with n at least 1, the natural logarithm of the Gamma function evaluated at n is at most n times the natural logarithm of n. Here the Gamma function value at n equals (n minus 1) factorial, so the claim bounds the logarithm of that factorial by n log n.
- Lemmas that a proof could use (1): [`log_factor_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/FlagExplicitConstantLeExpNegHalf.lean#L354). Descriptions are in the pack.

**A3:** For every positive integer n, ln(n+1) <= H_n <= ln(n)+1, and H_n = ln n + gamma + O(1/n). Strict ln(n) < H_n holds for n>=2.

Answer: a special case.

- [`dA_sum_inv_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/MSqDiagA.lean#L157) (a special case; judged by both models; in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled)): For every natural number N at least 1, the sum of the reciprocals 1/n over the integers n from 1 to N is at most 1 plus the natural logarithm of N.
- [`harm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TruncatedPerronPsi.lean#L576) (a special case; judged by both models; in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled)): For each natural number N, the sum of the reciprocals 1/k over k from 0 to N, with real arithmetic, is at most 1 plus the natural logarithm of N. Here the term at k = 0 is interpreted by the convention that 1/0 equals 0.
- [`harm_part`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PadicSubsetSums/StableGradedCounts/PropertyWOfEstimates.lean#L169) (a special case; judged by both models; in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled)): For every natural number M, the sum of the reciprocals 1/δ over the integers δ from 2 to M+1 is at most the natural logarithm of M+1.
- [`harmonic_pred_le_one_add_log`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LogNormCoeffSubLeBlockSphereLogMean.lean#L20) (a special case; judged by both models; in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled)): For every positive natural number n, the harmonic number H_{n-1} = 1 + 1/2 + ... + 1/(n-1), viewed as a real number, is at most 1 + ln n. Here the subtraction n - 1 is taken in the natural numbers, and ln denotes the natural logarithm.
- [`sum_inv_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GlobalSchurBounds/GlobalRankLatticeProofs/GenericFramesLetters.lean#L17) (a special case; judged by both models; in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled)): For every natural number N at least 1, the sum of the reciprocals 1/q over the integers q from 1 to N is at most 1 plus the natural logarithm of N.
- [`sum_range_inv_succ_le_one_add_log`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/AdmissibleSchurLemma.lean#L293) (a special case; judged by both models; in the base library: follows in a few lines from `harmonic_le_one_add_log` (a proof compiled)): For every natural number N, the sum over k from 0 to N-1 of 1/(k+1) is at most 1 plus the natural logarithm of N. In other words, the partial sum of the first N terms of the harmonic series is bounded above by 1 plus log N.

**A4:** Decision tree height bound: For any positive integer n, any binary tree with at least n! leaves has height at least ceil(log_2(n!)) >= n log_2(n) - n log_2(e).

Answer: no match found.

**A5:** Potential method inequality: For any sequence of states D_0, D_1, ..., D_m, real numbers c_1, ..., c_m, and potential function Phi mapping states to real numbers such that Phi(D_i) >= Phi(D_0) for all i, the sum sum_{i=1}^m c_i is at most sum_{i=1}^m (c_i + Phi(D_i) - Phi(D_{i-1})).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`pf_tele`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/GrowthBounds/BinomialRatio/PairFacts.lean#L17), [`strip_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/ThetaLogCoordinates/FockResolutionOnto/FockMonomialProofs/Vanish.lean#L38), [`sum_Icc_sub`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/EisensteinLatticeFunctionIsModularFormCoeffSeq.lean#L356), [`sum_Ico_tele`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/CasimirCoefficients/PhiDecayCore.lean#L89) and 2 more. Descriptions are in the pack.

### Hashing and data structures

**B1:** With m balls in n bins, expected number of colliding pairs is m(m-1)/(2n); and Pr[at least one collision] >= 1 - exp(-m(m-1)/(2n)) for m <= n.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Both formulas are true only when each ball is placed independently and uniformly at random. The statement never says how the balls are placed. 'Expected number' implies some random model, but that model is not specified. Under a non-uniform distribution the expected number of colliding pairs is larger than m(m-1)/(2n). (The restriction m <= n is not needed, since for m > n a collision is certain.) A precise statement, proposed by a model: If m balls are thrown independently and uniformly at random into n bins, the expected number of pairs of balls landing in the same bin is C(m,2)/n = m(m-1)/(2n). Moreover, Pr[no collision] = ∏_{i=1}^{m-1}(1 - i/n) <= exp(-m(m-1)/(2n)), so Pr[at least one collision] >= 1 - exp(-m(m-1)/(2n)). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`VandermondeOfHomogeneous.sum_card_Ioi`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/RemainderTerms/PVandermondeOfHomogeneous.lean#L11), [`sum_card_filter_lt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/AutomorphicForms/SphericalIntegral.lean#L124). Descriptions are in the pack.

**B2:** Universal hashing bound: If H is a family of hash functions from U to {0, 1, ..., m-1} such that Pr[h(x) = h(y)] <= 1/m for all distinct x, y in U, then for any subset S of U of size n and any x in U, the expected number of elements y in S - {x} with h(x) = h(y) is at most n/m.

Answer: no match found.

**B3:** Coupon collector's expectation: If balls are thrown independently and uniformly at random into n bins, the expected number of balls needed until every bin contains at least one ball is n H_n = n ln(n) + O(n).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`dA_sum_inv_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/MSqDiagA.lean#L157), [`harm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TruncatedPerronPsi.lean#L576), [`harm_part`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/PadicSubsetSums/StableGradedCounts/PropertyWOfEstimates.lean#L169), [`harmonic_pred_le_one_add_log`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/SemistableReduction/LogNormCoeffSubLeBlockSphereLogMean.lean#L20) and 2 more. Descriptions are in the pack.

**B4:** An AVL tree with n nodes has height h < 1.4405 log_2(n+2) - 0.3277.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`natLog_le_logb`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ResidueCharacters/NumBounds.lean#L29). Descriptions are in the pack.

**B5:** Kraft's inequality: For any prefix-free binary code with codeword lengths l_1, l_2, ..., l_n, the inequality sum_{i=1}^n 2^(-l_i) <= 1 holds; conversely, for any sequence of positive integers l_1, ..., l_n satisfying this inequality, there exists a prefix-free binary code with those codeword lengths.

Answer: no match found.

### Randomised algorithms

**C1:** Markov's inequality: For any non-negative random variable X with finite expectation E[X] and any a > 0, Pr[X >= a] <= E[X] / a.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`unwBack_lint`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/L2DbarEstimates/Localization/UnweightBack.lean#L69). Descriptions are in the pack.

**C2:** Chebyshev's inequality: For any random variable X with finite expectation mu and finite variance sigma^2, and any k > 0, Pr[|X - mu| >= k] <= sigma^2 / k^2.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`cheb_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/LocalDataTailBoundClosedFormLargeGaps.lean#L90), [`cheb_one`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/TailMassLeOfMajorantLengthMomentBound.lean#L33). Descriptions are in the pack.

**C3:** Multiplicative Chernoff bound: Let X = sum_{i=1}^n X_i be the sum of independent Bernoulli random variables with E[X] = mu. For any delta > 0, Pr[X >= (1 + delta) mu] <= (e^delta / (1 + delta)^(1 + delta))^mu, and for any 0 < delta < 1, Pr[X <= (1 - delta) mu] <= exp(-mu delta^2 / 2).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`one_le_exp_mul_pow`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/EventuallyBallSubset.lean#L734). Descriptions are in the pack.

**C4:** Yao's minimax principle: For any finite set of inputs X, finite set of deterministic algorithms A, and bounded cost function c(a, x), the minimum over all probability distributions p on A of max_{x in X} E_{a~p}[c(a, x)] equals the maximum over all probability distributions q on X of min_{a in A} E_{x~q}[c(a, x)].

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`exists_le_wtSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/KernelHalfChainNumbersAnyLevelPrime.lean#L460). Descriptions are in the pack.

**C5:** Symmetric Lovasz Local Lemma: Let A_1, ..., A_n be events in a probability space such that Pr[A_i] <= p for all i, and each event A_i is mutually independent of all but at most d other events. If e p (d + 1) <= 1, where e is the base of the natural logarithm, then Pr[none of A_1, ..., A_n occur] > 0.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`pow_le_prod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/ThickFrames/MarkedGe.lean#L21). Descriptions are in the pack.

### Fast arithmetic

**D1:** Discrete Fourier transform convolution theorem: For any two vectors a, b in C^n, the discrete Fourier transform of their cyclic convolution a * b equals the componentwise product of their discrete Fourier transforms: DFT(a * b)_k = DFT(a)_k * DFT(b)_k for all k = 0, ..., n-1.

Answer: no match found.

**D2:** Chinese Remainder Theorem: If m_1, m_2, ..., m_k are pairwise coprime positive integers and M = m_1 m_2 ... m_k, then for any integers a_1, ..., a_k, there exists a unique integer x modulo M such that x = a_i (mod m_i) for all i = 1, ..., k.

Answer: a special case.

- [`chineseRemainder_fst_snd_eq_castHom`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/SiegelFixedPoints/TwistColumnZero.lean#L831) (a special case; judged by both models; not found in the base library by the checks): Let L and Q be coprime natural numbers, and let x be an element of the integers modulo LQ. Under the Chinese remainder isomorphism, the first component of x is its reduction modulo L, and the second component is its reduction modulo Q.
- [`crt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoTameRelationProjected.lean#L239) (a special case; judged by both models; in the base library: follows in a few lines from `ZMod.chineseRemainder` (a proof compiled)): Let m and n be coprime natural numbers, and let a and b be integers. If a and b are congruent to each other modulo m and also modulo n, then a and b are congruent modulo the product mn.
- [`exists_common`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/IsobaricBaseChange/IntegralCoefficientBaseChange/UnitaryBaseChangeCharacters/UnitaryBaseChangeLemmas/FiniteRefSign.lean#L57) (a special case; judged by both models; not found in the base library by the checks; a model names `Ideal.exists_forall_sub_mem_ideal` in Mathlib as a more general fact (not certified)): Let A be a commutative ring and let (R_i) be finitely many commutative rings, each with a surjective ring homomorphism from A. Suppose q_i are pairwise coprime elements of A, each mapped to zero in R_i. Then for any choice of elements z_i in R_i, there exists a single element f of A whose image in each R_i equals z_i (a Chinese remainder type statement).
- [`exists_unit_crt`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/CycGrp.lean#L133) (a special case; judged by both models; not found in the base library by the checks): Let A and B be coprime positive natural numbers, and let x and y be natural numbers with x coprime to A and y coprime to B. Then there exists a unit u of the ring of integers modulo AB whose least nonnegative representative is congruent to x modulo A and congruent to y modulo B.
- [`exists_unit_three`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/OfCharFrame.lean#L34) (a special case; judged by both models; not found in the base library by the checks): Let a, b, c be pairwise coprime natural numbers with abc nonzero, and let x, y, z be natural numbers with x coprime to a, y coprime to b, and z coprime to c. Then there exists a unit u of the integers modulo abc whose representative in {0, ..., abc−1} is congruent to x modulo a, to y modulo b, and to z modulo c.
- [`sc1`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiDist.lean#L66) (a special case; judged by both models; not found in the base library by the checks): Let N, M₀, l and j be natural numbers with l coprime to N and to j, and let s and t be residues modulo N·M₀ and l·M₀ respectively, whose reduction modulo M₀ equals the reduction of j·s (as an integer) modulo M₀. Then there is exactly one residue s' modulo N·l·M₀ that reduces to s modulo N·M₀ and for which j·s' (taken as an integer) reduces to t modulo l·M₀.
- Lemmas that a proof could use (2): [`crt_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/FerreroWashingtonIndex/ToKOf.lean#L1287), [`exists_coprime_modEq_of_modEq_one_div`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L1540). Descriptions are in the pack.

**D3:** Fermat's Little Theorem: If p is a prime number and a is an integer not divisible by p, then a^(p-1) = 1 (mod p).

Answer: a full statement.

- [`fermat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaussSumFiltrations/ExistsHilbertModularFormCongrOne.lean#L905) (a full statement; read against the Lean statement; not found in the base library by the checks): Let p be a prime and let r be a rational number whose image in the p-adic numbers has absolute value 1. Then the p-adic absolute value of r raised to the power p minus 1, minus 1, is at most 1/p.
- [`fermat`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaussSumFiltrations/ThetaTranslateIntegralCongruentOneModPrime.lean#L341) (a special case; judged by both models; not found in the base library by the checks): Let p be a prime number and let u be a p-adic number with absolute value 1. Then the p-adic absolute value of u^(p-1) - 1 is at most 1/p.
- Lemmas that a proof could use (2): [`main`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/BcrisRegularOfTensorInj.lean#L271), [`unit_of_not_dvd`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CoefPosEqZero.lean#L78). Descriptions are in the pack.

**D4:** If a > b > 0 and Euclid's algorithm takes k >= 1 steps, then a >= F_{k+2} and b >= F_{k+1}; hence k = O(log b), with k <= log_phi(b) + 1 roughly, which is below 5 log_10(b) + 1.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Lamé's bound a >= F_{k+2}, b >= F_{k+1} is right, but the word "roughly" makes the conclusion uncheckable. The bound is in fact exact: b >= F_{k+1} >= phi^{k-1}, so k <= log_phi(b) + 1. Also, "below" fails at b = 1, where k = 1 = 5 log_10(1) + 1; it should be "at most". A precise statement, proposed by a model: Let F_1 = F_2 = 1. If a > b > 0 and Euclid's algorithm performs k >= 1 division steps on (a, b), then a >= F_{k+2} and b >= F_{k+1}. Since F_{k+1} >= phi^{k-1}, it follows that k <= log_phi(b) + 1 <= 5 log_10(b) + 1. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`log_step`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/DegreeUnderTranslation.lean#L14). Descriptions are in the pack.

**D5:** Karatsuba multiplication identity: For any A = A_1 B + A_0 and C = C_1 B + C_0 in a commutative ring, the product A C equals A_1 C_1 B^2 + ((A_1 + A_0)(C_1 + C_0) - A_1 C_1 - A_0 C_0) B + A_0 C_0.

Answer: no match found.

### Graph algorithms

**E1:** Max-flow min-cut theorem: In any directed flow network with non-negative edge capacities, a source s, and a sink t, the maximum value of an s-t flow equals the minimum capacity of an s-t cut.

Answer: no match found.

**E2:** Euler's formula for planar graphs: For any connected planar graph with V vertices, E edges, and F faces in a planar embedding, V - E + F = 2; consequently, any simple planar graph with V >= 3 vertices has at most 3V - 6 edges.

Answer: no match found.

**E3:** Hall's Marriage Theorem: A finite bipartite graph G = (A union B, E) has a matching that covers every vertex in A if and only if for every subset S of A, the neighborhood N(S) in B has size at least |S|.

Answer: no match found.

**E4:** Cut property of minimum spanning trees: In any connected undirected graph with edge weights, if S is a proper non-empty subset of the vertices V and e is an edge of minimum weight crossing the cut (S, V - S), then e belongs to some minimum spanning tree of the graph.

Answer: no match found.

**E5:** Handshaking lemma: In any finite undirected graph G = (V, E), the sum of the degrees of all vertices equals twice the number of edges: sum_{v in V} deg(v) = 2|E|.

Answer: a special case.

- [`symm_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/CasimirAlgebra/TensorRelationsGL/PWallAlgA.lean#L232) (a special case; read against the Lean statement; not found in the base library by the checks): Let g be a function from pairs of indices in {0, ..., m-1} to an additive commutative monoid V, with g symmetric (g(i,j) = g(j,i)). Then the sum of g(j,p) over all pairs of distinct indices j, p both less than k equals twice the sum of g(i,j) over pairs i < j with j less than k.
- Lemmas that a proof could use (1): [`sum_le_weighted`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/AssemblyConditional.lean#L1500). Descriptions are in the pack.

### Linearity of expectation

**R1:** E[sum X_i] = sum E[X_i] for any random variables, with no independence required; used with indicator variables.

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. Linearity of expectation needs the sum to be finite and each E[X_i] to exist and be finite. The statement says "for any random variables", and Mitzenmacher & Upfal (Thm 2.1) do state these hypotheses. For a countably infinite sum the identity can fail: take U uniform on (0,1) and Y_n = n·1{U<1/n} − (n+1)·1{U<1/(n+1)}; each E[Y_n]=0, but the sum Y_1+Y_2+... equals 1 almost surely, so E[ΣY_n]=1. With a finite sum and infinite expectations, e.g. X_1=Y and X_2=−Y with E[Y]=∞, the right side is the undefined form ∞−∞. A precise statement, proposed by a model: For any finite collection of random variables X_1,…,X_n, each with finite expectation, E[X_1+…+X_n] = E[X_1]+…+E[X_n], whether or not the X_i are independent. In particular this holds for indicator variables. For countably many variables it holds if the X_i are nonnegative, or if Σ E[|X_i|] < ∞. Not yet confirmed by a person of the field.

- [`int_list`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/WordIntegralScaling.lean#L20) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let μ be a measure on a measurable space α, let l be a finite list of indices from a type ι, and for each index i let L i be a continuous complex-linear map from a complete normed complex space E to itself, with φ i a function from α to E. If each φ i is integrable with respect to μ for every i in l, then the sum over l of L i applied to φ i p is integrable, and its integral equals the sum over l of L i applied to the integral of φ i.
- [`integral_listSum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/RegularisedPairingViaPhase.lean#L721) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks; a model names `List.sum_hom_rel` in Mathlib as a more general fact (not certified)): Let μ be a measure on a measurable space α, let l be a finite list of indices from a type ι, and let each φ T (for T in l) be a complex-valued function on α that is integrable with respect to μ. Then the pointwise sum over the list of these functions is integrable, and its integral equals the sum over the list of the individual integrals.
- [`integral_map_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CapelliUnderIntegral.lean#L32) (a special case; a stronger model, against the Lean statement; in the base library: follows in a few lines from `MeasureTheory.integral_finsetSum` (a proof compiled)): Let (α, μ) be a measure space and E a real normed space, and let L be a finite list of indices with functions φ_i from α to E, each integrable with respect to μ for every index i in L. Then the integral of the sum over L of φ_i(x) with respect to μ equals the sum over L of the integrals of the φ_i.
- [`integral_tsum_dom`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/RepresentationTheoryGL/RegularisedSiegelWeil/SingularNullSets/LCfRelA.lean#L102) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks; a model names `MeasureTheory.integral_tsum` in Mathlib as a more general fact (not certified)): Let μ be a finite measure on a measurable space α, and let F be a family, indexed by an arbitrary type ι, of complex-valued functions on α, each almost everywhere measurable with respect to μ. Suppose there are real numbers u_i that are summable and bound each |F_i(a)| uniformly in a; then the integral of the sum of the F_i equals the sum of the integrals of the F_i.
- Lemmas that a proof could use (2): [`exch`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/SiegelWeilActions/Exch.lean#L18), [`integrable_map_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CapelliUnderIntegral.lean#L23). Descriptions are in the pack.

### Union bound

**R2:** Pr[union of A_i] <= sum Pr[A_i] for any events.

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what the index i ranges over. The union bound needs a finite or countable collection of events. For an uncountable family it fails: with X uniform on [0,1] and events A_x = {X = x}, the union has probability 1 while every term is 0. A precise statement, proposed by a model: For any finite or countably infinite sequence of events A_1, A_2, ... in a probability space, Pr[∪_i A_i] ≤ Σ_i Pr[A_i]. Not yet confirmed by a person of the field.

- [`lintegral_biUnion_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/CountTypedOfVolumeStep.lean#L1331) (a special case; a stronger model, against the Lean statement; in the base library: follows in a few lines from `MeasureTheory.lintegral_iUnion_le` (a proof compiled)): For a measure μ on a measurable space α, a finite family of sets A i indexed by a finite set of indices s, and a function f from α to the extended nonnegative reals, the lower Lebesgue integral of f over the union of the sets A i (for i in s) with respect to μ is at most the sum over i in s of the lower Lebesgue integrals of f over each A i.
- Lemmas that a proof could use (2): [`encard_biUnion_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/GroundTheory/HeightsAndTheta/Heights/OrbitLimits/PComponentsGenericCount.lean#L47), [`encard_biUnion_le'`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/EncardBiUnionLe.lean#L76). Descriptions are in the pack.

### Amortized analysis doubling

**R3:** Dynamic array doubling gives amortized O(1) per append: n appends cost at most 3n.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bound depends on two things the statement leaves out. First, the cost model: each elementary insertion or copy must cost 1. Second, the starting state: an empty table with initial capacity 1. Starting from a full table holding m elements, a single append already costs m+1 > 3. A precise statement, proposed by a model: Start from an empty dynamic array of capacity 1 that doubles its capacity when full. Charge 1 per element written, including each element copied during a resize. Then any sequence of n appends costs at most 3n in total, so the amortized cost per append is O(1). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`chain`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/IntegralMomentReduction/SIntB.lean#L538). Descriptions are in the pack.

### Sorting lower bound

**R4:** Any comparison sort requires Omega(n log n) comparisons in the worst case and on average.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The worst-case claim is CLRS Theorem 8.1, but 'on average' names no input distribution. The average-case bound holds only for a uniformly random permutation of n distinct keys: if inputs are almost always already sorted, insertion sort uses about n-1 comparisons on average. A precise statement, proposed by a model: Any comparison sort makes Omega(n log n) comparisons in the worst case on inputs of n distinct keys. When the input is a uniformly random permutation of n distinct keys (all n! orders equally likely), the expected number of comparisons is also Omega(n log n), since the decision tree has n! leaves and its average leaf depth is at least log2(n!). Not yet confirmed by a person of the field.

### Primality testing

**R5:** Miller-Rabin: for odd composite n, at most 1/4 of bases a are witnesses-free (strong liars), so error <= 4^{-k}.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The bound itself (Rabin–Monier) is right, but k is never defined. The statement also omits that the k bases are chosen independently and uniformly from {1,…,n−1}, which the conclusion 'error ≤ 4^{-k}' depends on. A precise statement, proposed by a model: If n is an odd composite integer, then at most (n−1)/4 of the bases a ∈ {1,…,n−1} are strong liars for n (for n > 9, at most φ(n)/4 are). Hence, if the Miller–Rabin test is run with k bases chosen independently and uniformly at random from {1,…,n−1}, the probability that it declares n prime is at most 4^{-k}. Not yet confirmed by a person of the field.
