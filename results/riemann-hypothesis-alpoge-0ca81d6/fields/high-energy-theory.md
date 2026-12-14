# What the proof holds for high-energy theory

**In short:** Of the 29 facts on this list, the proof holds a full statement for 1 and a special case for 2. For 15 it holds only general lemmas, and for 11 no match was found. On its route, the proof relies on 9 published results that the field uses itself and 28 about objects the field works with, by the judgement of two models; see "On the route of the proof". The page does not say whether a theorem is new: most full statements are textbook facts, and what they gain here is a machine-checked formal version.

| Needs with | Both models agree, or the Lean statement was read | One model is enough |
|---|---|---|
| a full statement | 1 | 1 |
| a special case | 2 | 6 |
| only a lemma that a proof of it could use | 15 | 21 |
| no match found | 11 | 1 |

Quote the first column. The second shows how much more the screening touched.

| Area | Facts | Full statement | Special case | Lemma only | No match found |
|---|---|---|---|---|---|
| Modular forms | 5 | 1 | 0 | 3 | 1 |
| Theta functions and surfaces | 5 | 0 | 0 | 2 | 3 |
| Lattices and q-series | 5 | 0 | 1 | 1 | 3 |
| Lie algebras | 5 | 0 | 0 | 2 | 3 |
| Conformal field theory | 4 | 0 | 1 | 2 | 1 |
| Modular invariance partition functions | 1 | 0 | 0 | 1 | 0 |
| Modular differential equations | 1 | 0 | 0 | 1 | 0 |
| Lattice vertex algebras | 1 | 0 | 0 | 1 | 0 |
| Narain moduli space | 1 | 0 | 0 | 1 | 0 |
| Affine characters modularity | 1 | 0 | 0 | 1 | 0 |

## Using this page

- **With an AI assistant:** give it `packs/README.md`, `packs/high-energy-theory.needs.json` and `packs/high-energy-theory.jsonl`, and ask your question. The pack holds every theorem listed here with what is needed to judge it.
- **To read a Lean statement:** `python scripts/gleaner_query.py statement <theorem>` fetches it from the source repository. Read it before relying on a description: descriptions were written by a model.
- **To take a theorem into your own Lean project:** the pack gives the command for each theorem whose proof needs only the base library; the steps are in `packs/README.md`.
- **The list of facts** was drafted and reviewed by language models. Each fact is one sentence written to search with, and a sentence can leave out a hypothesis of the theorem it names; where two stronger models found that, the page says so under the fact. A fact that is not on the list was not looked for.

## Correct or extend this page

If you know this field, a note from you improves this page for everyone after you. A note needs three things: the identifier of the fact (the bold letter and number in front of it, such as **A1**), what is wrong or missing, and what it should say. A fact of the field that the list lacks, or a theorem whose answer is wrong, is reported the same way.

- **With a Hugging Face account:** [open a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) and write the note there.
- **With a GitHub account:** [open an issue](https://github.com/gleaner-project/gleaner/issues/new?template=field_note.md&title=Note+on+high-energy-theory%3A+); the form asks for the same three things.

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

- **A definition:** [UJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SatakeDualWeyl/Statement.lean#L27) [definition that the proof introduces]. Lorentz groups O(1,3), unitary groups and symplectic groups are defined as groups preserving a form J and serve as symmetry and gauge groups. In the proof: a definition of the proof that 9,634 declarations need; its statement needs 3 definitions of the proof.
- **A definition:** [inUJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/RealPlaceAnalysis/Complexify.lean#L12) [definition that the proof introduces]. Indefinite unitary groups U(p,q), e.g. SU(2,2) as the conformal group in twistor theory, appear in symmetry analysis. In the proof: a definition of the proof that 5,484 declarations need; its statement needs 1 definitions of the proof.
- **A definition:** [IsUnimodular](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/HermitianLattices/StatementLat.lean#L37) [definition that the proof introduces]. Even self-dual (unimodular) lattices such as Narain lattices define consistent string compactifications and lattice conformal field theories. In the proof: a definition of the proof that 4,941 declarations need; its statement needs 2 definitions of the proof.
- **A definition:** [UJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/RealPlaceAnalysis/Complexify.lean#L44) [definition that the proof introduces]. Indefinite unitary groups like SU(2,2) and U(p,q) appear as conformal and spacetime symmetry groups and in representation theory of noncompact groups. In the proof: a definition of the proof that 3,603 declarations need; its statement needs 2 definitions of the proof.
- **A definition:** [UJset](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SharpRestriction/CuspSpanNormBounds/RelevantZeroGramTerms.lean#L70) [definition that the proof introduces]. Indefinite unitary groups U(p,q) appear as noncompact symmetry groups, e.g. SU(2,2) conformal group and supergravity coset scalar manifolds. In the proof: a definition of the proof that 1,640 declarations need; its statement needs 2 definitions of the proof.
- **A definition:** [mob](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/Definitions/Foundations/ExpUpper.lean#L17) [definition that the proof introduces]. Möbius/modular transformations of the torus modulus τ underpin modular invariance in string theory and S-duality. In the proof: a definition of the proof that 1,291 declarations need; its statement needs 2 definitions of the proof.
- **Derived from hypotheses, not proved outright:** [Weyl dimension formula for GL_n representations via nabla and delta squares](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/GlobalTheta/FiniteDimensionalNablaSq.lean#L11) (Weyl). Dimension counting of GL_n (and SU(n)) representations via Weyl's formula is used to determine multiplet sizes of gauge and flavour symmetry representations in particle physics. In the proof: a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement; its statement needs 15 definitions of the proof.
- **A theorem of the proof:** [Literature assumptions imply resolution of singularities in characteristic zero](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean) [theorem on the main line of the proof]. Used in resolving singular Calabi–Yau varieties for string compactifications, and in blow-up/sector decomposition methods for regularizing Feynman integrals. In the proof: a theorem of the proof, 6 steps from the main theorem; its statement needs 6 definitions of the proof.
- **A theorem of the proof:** [Literature statements imply principalisation with normal crossings in characteristic zero](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean) [theorem on the main line of the proof]. Sector decomposition of Feynman parametric integrals relies on resolution and principalisation to normal crossings to isolate dimensionally regulated divergences. In the proof: a theorem of the proof, 6 steps from the main theorem; its statement needs 7 definitions of the proof.

About objects the field works with, named by both models:

- **A definition:** [splitTorusAff](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SemiabelianSchemes/SplitTori/SplitTorusAff.lean#L27) [definition that the proof introduces]. Algebraic tori and toric varieties underlie toric geometry constructions of Calabi–Yau compactifications and mirror symmetry in string theory. In the proof: a definition of the proof that 2,450 declarations need; its statement needs 1 definitions of the proof.
- **A definition:** [inUJ](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/DefsRep.lean#L14) [definition that the proof introduces]. Indefinite unitary groups like U(2,2) appear as conformal/spacetime symmetry groups and in twistor theory. In the proof: a definition of the proof that 1,946 declarations need; its statement needs 1 definitions of the proof.
- **A definition:** [inG](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/RealPlaceAnalysis/Complexify.lean#L15) [definition that the proof introduces]. Indefinite unitary Lie algebras u(p,q) appear among the noncompact symmetry and conformal algebras of physical theories, such as su(2,2) and the Lorentz algebra. In the proof: a definition of the proof that 1,330 declarations need; its statement needs 1 definitions of the proof.
- **Proved in the proof:** [Harish-Chandra module theory for unitary representations of real groups](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/HarishChandraModulesOn.lean#L43) (Harish-Chandra). Unitary representations of real Lie groups and their Harish-Chandra modules underpin representation-theoretic approaches to conformal and gauge symmetry in high-energy physics. In the proof: a theorem of the proof has exactly this statement; its statement needs 41 definitions of the proof.
- **Proved in the proof:** [Existence of discrete series representations of real unitary groups](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/AutomorphicForms₂/DsExistsOfDiscreteSeriesExists.lean#L13). Unitary representations of real classical groups and their discrete series appear in representation-theoretic treatments of gauge and spacetime symmetries. In the proof: a theorem of the proof has exactly this statement; its statement needs 23 definitions of the proof.
- **Proved in the proof:** [Uniqueness of discrete series representations of U_J up to intertwining](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/AutomorphicForms₂/DiscreteSeriesUpqUniqueOfClassification.lean#L10). Discrete series representations of unitary groups and their intertwining uniqueness underpin representation-theoretic constructions of field theories and symmetry classifications studied in high-energy physics. In the proof: a theorem of the proof has exactly this statement; its statement needs 28 definitions of the proof.
- **Proved in the proof:** [Harish-Chandra analyticity of admissible matrix coefficients with dense Levi submodules](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/AdmissibleCoefficientsAnalytic.lean#L26) (Harish-Chandra). Unitary representations of real semisimple Lie groups and their matrix coefficients appear in harmonic analysis underpinning conformal and Lorentz group representation theory in quantum field theory. In the proof: a theorem of the proof has exactly this statement; its statement needs 38 definitions of the proof.
- **Derived from hypotheses, not proved outright:** [Harish-Chandra characters: regularity, discrete series, Weyl integration, induced support](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/DiscreteSeriesCharacter.lean#L301) (Harish-Chandra). Characters of real Lie groups and Weyl integration formulas on Cartan tori appear in representation-theoretic treatments of gauge and spacetime symmetry groups. In the proof: a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement; its statement needs 94 definitions of the proof.
- **Derived from hypotheses, not proved outright:** [Tamagawa number of special unitary groups equals one (Published)](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/Divisors₂/TamagawaSpecialUnitary.lean#L11). Tamagawa numbers and special unitary group volumes arise in string compactifications and arithmetic aspects of quantum field theory, though the Tamagawa-number-one statement itself is not used there. In the proof: a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement; its statement needs 29 definitions of the proof.
- **Proved in the proof:** [Polynomial growth bound for cusp forms on the adelic group (cusp decay bound)](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/UnifModGrowthOfIsUnifModerate.lean#L17). Automorphic forms on adelic groups and their cusp decay bounds appear in string-theory and conformal-field-theory contexts such as Eisenstein and modular-type spectral expansions, which physicists study. In the proof: a theorem of the proof has exactly this statement; its statement needs 606 definitions of the proof.
- **Derived from hypotheses, not proved outright:** [Irreducible unitary representations of linearly reductive groups are admissible](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/IrreducibleUnitaryAdmissible.lean#L19). Unitary irreducible representations of Lie groups (Lorentz and Poincare groups) classify particles, and admissibility of such representations is studied in harmonic analysis on these groups. In the proof: a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement; its statement needs 7 definitions of the proof.
- **Derived from hypotheses, not proved outright:** [Matrix coefficients of K-finite vectors are analytic on the group](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/KFiniteCoefficientsAnalytic.lean#L19). Harmonic analysis on Lie groups and their unitary representations, whose matrix coefficients are studied here, is used in representation-theoretic approaches to gauge symmetries and particle multiplets. In the proof: a theorem of the proof derives it from hypotheses; the proof does not hold a theorem with exactly this statement; its statement needs 7 definitions of the proof.
- and 16 more in `packs/high-energy-theory.route.jsonl`.

One of the two models named 148 more; they are in `packs/high-energy-theory.route.jsonl`.

## Facts with a full statement or a special case

| Need | Theorem | Relation | Judged by | Base library | Proof needs only the base library |
|---|---|---|---|---|---|
| A1 | [`tendsto_realEisenstein_sub_pole`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean#L377) | full statement | both models | not found in the base library by the checks | no |
| C4 | [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L80) | special case | a stronger model, against the Lean statement | not found in the base library by the checks; a model names `Real.tsum_eq_tsum_fourier` in Mathlib as a special case of it (not certified) | no |
| C4 | [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | no |
| E5 | [`integral_conj_entry_mul_entry`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/IntegralConjInnerMulInnerOfIsEmptyEquiv.lean#L206) | special case | a stronger model, against the Lean statement | not found in the base library by the checks | no |

## Every fact on the list

### Modular forms

**A1:** Kronecker's first limit formula: for E(z,s)=sum' y^s/|mz+n|^{2s}, E(z,s)=pi/(s-1)+2pi(gamma-log2-log(sqrt(y)|eta(z)|^2))+O(s-1).

Answer: a full statement.

- [`tendsto_realEisenstein_sub_pole`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean#L377) (a full statement; judged by both models; not found in the base library by the checks): Fix a point τ in the upper half-plane. As the real variable s tends to 1 from above, the sum over all nonzero integer pairs (m, n) of Im(τ)^s divided by |mτ + n|^(2s), minus π/(s − 1), converges to 2π(γ − log 2) − π log Im(τ) − 2π log |η(τ)|², where γ is the Euler–Mascheroni constant and η is the Dedekind eta function.
- Lemmas that a proof could use (3): [`compare_expansions`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean#L420), [`log_norm_eta_sq`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean#L336), [`summable_realEisenstein`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean#L373). Descriptions are in the pack.

**A2:** The graded ring of holomorphic modular forms for SL(2, Z) is isomorphic to the polynomial ring C[E_4, E_6] generated by the normalized Eisenstein series E_4 and E_6 of weights 4 and 6.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`E4_eq_half_eisensteinSeries`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/GlobalTheory/GL3/CubicFields/EpsteinZeta/Jacobi.lean#L97), [`qExpansion_E₆`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsPolynomialModularJOfHasQExpansion.lean#L68). Descriptions are in the pack.

**A3:** The Dedekind eta function eta(tau) satisfies the modular transformation laws eta(tau + 1) = exp(pi i / 12) eta(tau) and eta(-1/tau) = sqrt(-i tau) eta(tau) for all tau in the upper half-plane, where the square root is taken with positive real part.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`qParam_one_vadd_eq_exp_mul`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SlashQExpansionCoeffWidthTransform.lean#L53), [`tendsto_realEisenstein_sub_pole`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean#L377). Descriptions are in the pack.

**A4:** The weighted zero count of a nonzero modular form of weight k for SL(2,Z), including the order at infinity, equals k/12 (valence formula).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what "weighted zero count" means. The content of the valence formula is exactly those weights: orders at i count 1/2, orders at ρ = e^{2πi/3} count 1/3, and zeros are counted once per SL(2,Z)-orbit in the upper half-plane, not over all of H. A precise statement, proposed by a model: Let f be a nonzero modular form of weight k for SL(2,Z). Then v_∞(f) + (1/2)v_i(f) + (1/3)v_ρ(f) + Σ* v_p(f) = k/12. Here ρ = e^{2πi/3}, v_p is the order of vanishing at p, and Σ* runs over the points p of H/SL(2,Z) other than the classes of i and ρ. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (2): [`eq_zero_of_fix`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ReducesOfDetEvMEqZero.lean#L272), [`exists_zero`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TendstoCoeffZero.lean#L40). Descriptions are in the pack.

**A5:** For a normalized Hecke eigenform of weight k>=2 and level N, |a_p| <= 2 p^((k-1)/2) for primes p not dividing N (Deligne).

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement omits the hypothesis that the form is a cusp form. Holomorphic Eisenstein series are also normalized Hecke eigenforms, and they violate the bound. A precise statement, proposed by a model: Let f = sum a_n q^n be a holomorphic cuspidal newform (normalized Hecke eigenform, a_1 = 1) of weight k >= 2, level N and some nebentypus. Then for every prime p not dividing N, |a_p| <= 2 p^{(k-1)/2} (Deligne for k >= 2; the case k = 2 goes back to Eichler–Shimura–Igusa). Not yet confirmed by a person of the field.

### Theta functions and surfaces

**B1:** Thomae's formula expresses the fourth powers of the even theta constants of a hyperelliptic Riemann surface as constant multiples of products of differences of its branch points.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. As written, "constant multiples" is wrong or unclear. The prefactor in Thomae's formula is c·(det A)^2, which depends on the curve through its period matrix; it is constant only in being the same for every characteristic. The statement also does not say that the formula covers only the non-singular even characteristics, those attached to subsets S of the branch points with |S ∘ U| = g+1, nor which branch points enter which product. A precise statement, proposed by a model: Let X be the hyperelliptic curve y^2 = ∏_{i=1}^{2g+2}(x−a_i) with a canonical homology basis, A the matrix of a-periods of the basis dx/y, …, x^{g−1}dx/y, and U the set of odd-indexed branch points. Then for every non-singular even characteristic η_S, with |S ∘ U| = g+1, θ[η_S](0)^4 = c (det A)^2 ∏_{i<j ∈ S∘U}(a_i−a_j) ∏_{i<j ∉ S∘U}(a_i−a_j), where c is independent of S (up to an 8th root of unity depending on conventions). Not yet confirmed by a person of the field.

**B2:** Jacobi's triple product identity states that for |q| < 1 and z != 0, the infinite product over n >= 1 of (1 - q^(2n))(1 + q^(2n-1) z^2)(1 + q^(2n-1) z^(-2)) equals the sum over all integers n of q^(n^2) z^(2n).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`multipliable_qp`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SmoothedSiegelUnitIndexAddIntVector.lean#L23). Descriptions are in the pack.

**B3:** theta_3^4 = theta_2^4 + theta_4^4 at z=0 (Jacobi identity).

Answer: no match found.

**B4:** The Riemann-Roch theorem states that for any divisor D on a compact Riemann surface of genus g with canonical divisor K, the dimensions of the associated linear systems satisfy l(D) - l(K - D) = deg(D) + 1 - g.

Answer: no match found.

**B5:** The Jacobi theta function theta_3(z, tau) satisfies the modular transformation law theta_3(z/tau, -1/tau) = sqrt(-i tau) exp(pi i z^2 / tau) theta_3(z, tau) for all z in C and tau in the upper half-plane.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`norm_thetaChar_term_le`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ThetaZeroMeanLogNormConjugatesOfWeber.lean#L403). Descriptions are in the pack.

### Lattices and q-series

**C1:** If L is an even unimodular lattice in R^n, then n is divisible by 8 and the theta series of L is a holomorphic modular form of weight n/2 for SL(2, Z).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`hasSum_f`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ReducesOfDetEvMEqZero.lean#L114), [`smul_of_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/UnramifiedIntegrals/ModBasic.lean#L50). Descriptions are in the pack.

**C2:** Up to isometry, the unique even unimodular lattice of rank 8 is the E_8 root lattice, and the only even unimodular lattices of rank 16 are E_8 + E_8 and D_16^+.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement never says the lattices are positive definite. Indefinite even unimodular lattices exist in these ranks, and they are standard in high-energy theory (Narain lattices), so the uniqueness and classification claims fail as written. A precise statement, proposed by a model: Up to isometry, the unique positive-definite even unimodular lattice of rank 8 is the E_8 root lattice. The only positive-definite even unimodular lattices of rank 16 are E_8 ⊕ E_8 and D_16^+. Not yet confirmed by a person of the field.

**C3:** Niemeier's theorem states that there are exactly 24 isomorphism classes of even unimodular lattices of rank 24, uniquely determined by their root systems, with the Leech lattice being the unique one having no roots.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement omits the hypothesis that the lattices are positive definite. In high-energy theory indefinite even unimodular lattices are common: for example the Narain-type lattices II_{12,12} and II_{20,4}, and the Lorentzian lattice II_{23,1}, all have rank 24, so without that hypothesis there are more than 24 classes. Niemeier's count holds once 'lattice' is read in the Euclidean, positive-definite sense used in Conway–Sloane; I rate it imprecise rather than incorrect because under that convention it is true. A precise statement, proposed by a model: Niemeier's theorem: up to isomorphism there are exactly 24 positive-definite even unimodular lattices of rank 24. Each is uniquely determined by its root system (the set of norm-2 vectors), which is either empty or of full rank 24, and the Leech lattice is the unique one with no roots. Not yet confirmed by a person of the field.

**C4:** The Poisson summation formula for a lattice L in R^n and a Schwartz function f states that the sum of f(x) over x in L equals (1 / vol(R^n / L)) times the sum of the Fourier transform f_hat(y) over y in the dual lattice L^*.

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The formula holds only for the Fourier normalization f_hat(y) = ∫ f(x) e^{-2πi x·y} dx, which the statement never specifies. Under the e^{-ik·x} convention common in high-energy physics, the sum would have to run over 2πL^* instead (e.g. for L = Z and f = e^{-πx^2} the stated identity then fails). The statement also takes for granted that L is full rank and that L^* = {y : x·y ∈ Z for all x ∈ L}. A precise statement, proposed by a model: Let L be a full-rank lattice in R^n with dual lattice L^* = {y ∈ R^n : x·y ∈ Z for all x ∈ L}, and let f be a Schwartz function with Fourier transform f_hat(y) = ∫ f(x) e^{-2πi x·y} dx. Then Σ_{x∈L} f(x) = (1/vol(R^n/L)) Σ_{y∈L^*} f_hat(y). Not yet confirmed by a person of the field.

- [`poisson`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SelfDualOfCovolumeOne.lean#L80) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks; a model names `Real.tsum_eq_tsum_fourier` in Mathlib as a special case of it (not certified)): Let G be a locally compact, second countable, Hausdorff topological abelian group with Haar measure μ, let Γ be a discrete subgroup with fundamental domain 𝓕 of measure 1, and let B be a pairing of G with itself, continuous in its first argument, symmetric, multiplicative in the first argument, of modulus one, whose characters vanishing on Γ are exactly the elements of Γ, and which separates points. Let f be a continuous, compactly supported function from G to the complex numbers such that the sum over Γ of the absolute values of the integrals of f(x) B(x, γ) against μ is finite. Then the sum over Γ of f(ξ) equals the sum over γ in Γ of the integral of f(x) B(x, γ) with respect to μ (Poisson summation).
- [`tsum_poisson_pi_int`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsEqTransposeMulDiagonalMul.lean#L207) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let f be a continuous complex-valued function on real n-space whose translates by integer lattice points are uniformly dominated on bounded sets by a summable family, and let F be its Fourier transform, assumed to satisfy the summability condition that the sum of the absolute values of F over the integer lattice converges. Then for every real vector u, the sum of f over the translates by lattice points of u equals the sum over lattice points n of exp(2πi n·u) times F(n), which is the Poisson summation formula.
- Lemmas that a proof could use (3): [`comb_of_basis`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/MembershipProofs/AdelicCharacterRationalDual.lean#L54), [`integral_fourier_schwartz`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FourierTransformMatrixSpaceInvolution.lean#L75), [`schwartz_inv`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanCompactSetDensityBoundedStatement.lean#L105). Descriptions are in the pack.

**C5:** The Rogers-Ramanujan identities state that for |q| < 1, the sum over n >= 0 of q^(n^2) / ((1-q)...(1-q^n)) equals the infinite product over n >= 0 of 1 / ((1 - q^(5n+1))(1 - q^(5n+4))), and the corresponding sum with q^(n^2+n) equals the product over n >= 0 of 1 / ((1 - q^(5n+2))(1 - q^(5n+3))).

Answer: no match found.

### Lie algebras

**D1:** Finite-dimensional complex simple Lie algebras are classified up to isomorphism by connected Dynkin diagrams into four infinite families A_n, B_n, C_n, D_n and five exceptional algebras E_6, E_7, E_8, F_4, G_2.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement gives no ranges for n in the four classical families. Without them the list is not an isomorphism classification: there are coincidences (B_1 ≅ A_1, C_2 ≅ B_2, D_3 ≅ A_3), and small cases such as D_1 and D_2 are not simple. The standard theorem states the ranges explicitly. A precise statement, proposed by a model: Isomorphism classes of finite-dimensional simple Lie algebras over C correspond bijectively to connected Dynkin diagrams. These are A_n (n≥1), B_n (n≥2), C_n (n≥3), D_n (n≥4), and the exceptional E_6, E_7, E_8, F_4, G_2, with distinct diagrams in this list giving non-isomorphic algebras. Not yet confirmed by a person of the field.

**D2:** The Weyl character formula states that for an irreducible finite-dimensional representation V_lambda of a complex semisimple Lie algebra with Weyl group W and Weyl vector rho, the character ch(V_lambda) equals (sum_{w in W} sgn(w) e^(w(lambda + rho))) / (sum_{w in W} sgn(w) e^(w(rho))).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`det_single_perm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/TopDegreeFormCoeffEqTensorSquareTopCoefficient.lean#L100). Descriptions are in the pack.

**D3:** The Weyl-Kac character formula states that for an integrable highest-weight representation of a symmetrizable Kac-Moody algebra, the character is given by the ratio of alternating sums over the affine Weyl group W analogously to the finite-dimensional Weyl character formula.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. No formula is actually given: 'ratio of alternating sums … analogously' cannot be checked as written. The sum is also misnamed as being over the 'affine Weyl group'; for a general symmetrizable Kac-Moody algebra (finite, hyperbolic, etc.) it runs over the algebra's own Weyl group, which is affine only in the affine case. A precise statement, proposed by a model: Let g be a symmetrizable Kac-Moody algebra with Weyl group W, positive roots Δ_+ with multiplicities mult(α), and Weyl vector ρ. Let L(Λ) be the irreducible highest-weight module with dominant integral highest weight Λ. Then ch L(Λ) = Σ_{w∈W} ε(w) e^{w(Λ+ρ)−ρ} / ∏_{α∈Δ_+} (1−e^{−α})^{mult(α)}, where ε(w) = (−1)^{ℓ(w)}; for Λ = 0 this gives the Weyl-Kac denominator identity. Not yet confirmed by a person of the field.

**D4:** Macdonald's denominator identity for an affine Kac-Moody algebra equates the alternating sum over the Weyl group of e^(w(rho) - rho) to an infinite product over the positive roots weighted by their multiplicities.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what is being multiplied. 'An infinite product over the positive roots weighted by their multiplicities' does not specify the factors (1 - e^{-α}) raised to the power mult α, so the identity as written cannot be checked. 'Alternating' should also be pinned to the sign ε(w) = (-1)^{ℓ(w)}. A precise statement, proposed by a model: For an affine (more generally, symmetrizable) Kac–Moody algebra with Weyl group W, Weyl vector ρ and positive roots Δ_+ (real and imaginary, with multiplicities mult α), one has ∏_{α∈Δ_+} (1 − e^{−α})^{mult α} = Σ_{w∈W} ε(w) e^{w(ρ)−ρ}, where ε(w) = (−1)^{ℓ(w)}. In the affine case, specializing this identity gives Macdonald's identities for powers of the Dedekind η-function. Not yet confirmed by a person of the field.

**D5:** By the Sugawara construction, for an untwisted affine Kac-Moody algebra g_hat at level k != -h^v (where h^v is the dual Coxeter number), the normal-ordered quadratic Casimir of the currents generates a Virasoro algebra with central charge c = k dim(g) / (k + h^v).

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`casimir_comm_gen`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CasimirCentralAndOnHighestWeight.lean#L13). Descriptions are in the pack.

### Conformal field theory

**E1:** The Kac determinant formula states that the determinant of the Shapovalov form on the Verma module M(c, h) of the Virasoro algebra at level N is proportional to the product over positive integers r, s with r s <= N of (h - h_{r,s}(c))^p(N - rs), where p is the integer partition function.

Answer: no match found.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement uses h_{r,s}(c) but never defines it, and the formula has no content without the explicit Kac values. It also says only "proportional", without saying that the constant is nonzero and independent of c and h. A precise statement, proposed by a model: For the Virasoro Verma module M(c,h), the determinant of the Shapovalov form on the level-N weight space equals A_N ∏_{r,s≥1, rs≤N} (h − h_{r,s}(c))^{p(N−rs)}. Here A_N is a nonzero constant independent of c and h, p is the partition function, and h_{r,s}(c) = (1/48)[(13−c)(r²+s²) + √((c−1)(c−25))(r²−s²) − 24rs − 2 + 2c]. Not yet confirmed by a person of the field.

**E2:** For c<1, unitary highest-weight Virasoro representations occur only if c=1-6/(m(m+1)), m>=2 integer, and h=h_{r,s}=((m+1)r-ms)^2-1)/(4m(m+1)), 1<=s<=r<=m-1 (equivalently 1<=r<=m-1, 1<=s<=m). Conversely all of these are unitary.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (1): [`bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/CrystallineBaseChange/HolVec.lean#L44). Descriptions are in the pack.

**E3:** The Verlinde formula states that in a rational conformal field theory, the fusion coefficients N_{ij}^k are given by sum_m S_{im} S_{jm} S_{km}^* / S_{0m}, where S is the unitary modular S-matrix of the characters.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (2): [`conjTranspose_mul_diagonal_mul_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsUnitaryBlockEmbeddingOntoStabiliser.lean#L39), [`recon`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/UnitaryIsometries.lean#L256). Descriptions are in the pack.

**E5:** The Peter-Weyl theorem states that for a compact Lie group G, the matrix coefficients of its irreducible finite-dimensional unitary representations form an orthogonal basis of L^2(G).

Answer: a special case.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement does not say which matrix coefficients are meant. Orthogonality holds only for one representative of each equivalence class of irreducible representations, with coefficients taken in an orthonormal basis of each representation space. Arbitrary coefficients ⟨π(g)v,w⟩, or coefficients of equivalent copies of the same representation, are not mutually orthogonal (e.g. χ_n and 2χ_n on U(1)). The Haar measure defining L^2(G) is also left implicit. A precise statement, proposed by a model: Let G be a compact Lie group with normalized Haar measure, and choose one irreducible unitary representation π for each equivalence class, together with an orthonormal basis of its space V_π. Then the functions g ↦ √(dim V_π)·⟨π(g)e_j, e_i⟩ form an orthonormal basis of L^2(G), so the matrix coefficients span a dense subspace of L^2(G) and are mutually orthogonal. Not yet confirmed by a person of the field.

- [`integral_conj_entry_mul_entry`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/IntegralConjInnerMulInnerOfIsEmptyEquiv.lean#L206) (a special case; a stronger model, against the Lean statement; not found in the base library by the checks): Let ρ be an irreducible unitary representation of a compact group G on a finite-dimensional complex inner product space V, with G carrying a probability measure μ (the setting is from the statement's context). For any orthonormal basis b indexed by a finite type ι, and any indices i, j, i', j' in ι, the integral over G with respect to μ of the product of the conjugate of the (i, j) matrix entry of ρ(k) and the (i', j') matrix entry of ρ(k) equals 1 divided by the dimension of V if i = i' and j = j', and 0 otherwise.
- Lemmas that a proof could use (5): [`integral_conj_character_mul_character_self`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/CovolumeBounds/IntegralConjInnerMulInnerOfIsEmptyEquiv.lean#L215), [`memLp_coef`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/SchurOrthogonalitySquareIntegrable.lean#L228), [`memLp_coefficients`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/TensorRepresentations/TraceFormulaI.lean#L57), [`memLp_of_ne`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/DiscreteSeriesExistence/SqIntA.lean#L150) and 1 more. Descriptions are in the pack.

### Modular invariance partition functions

**R1:** A one-loop torus partition function is modular invariant; a holomorphic CFT with c=24 has Z=J(tau)+const.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement puts two facts together. The first, "a one-loop torus partition function is modular invariant", is too vague: it does not say for which theory or which partition function, and a chiral or holomorphic CFT's character is invariant only up to a phase unless c is a multiple of 24. In the second fact, J and the constant are not defined (J = j − 744, and the constant is the number of weight-1 currents). A precise statement, proposed by a model: For a consistent 2D CFT, the full torus partition function Z(τ, τ̄) = Tr q^{L_0 − c/24} q̄^{L̄_0 − c̄/24} is invariant under SL(2,Z). For a holomorphic (meromorphic) CFT with c = 24 and a unique vacuum, Z(τ) = J(τ) + N, where J = j − 744 = q^{-1} + 196884 q + … and N is the number of weight-1 states (currents). Not yet confirmed by a person of the field.

- Lemmas that a proof could use (7): [`eq_of_finite_modular_family`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/FiniteAbsLeOneMulMemRange.lean#L34), [`hasSum_f`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ReducesOfDetEvMEqZero.lean#L114), [`levelOne_mul_slash`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/OddWeightModularCuspDimensionLowerBound.lean#L1399), [`mdiff_comp_sl`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ModularFunctionFractionFieldSaturation.lean#L417) and 3 more. Descriptions are in the pack.

### Modular differential equations

**R2:** The ring of quasi-modular forms is closed under derivative via Ramanujan identities for E_2, E_4, E_6.

Answer: only a lemma that a proof of it could use.

- Lemmas that a proof could use (6): [`der_prod`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ThetaShiftFourierTermTranslationGaugeStatement.lean#L875), [`deriv_aeval`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/WeilBound/CoreStatements/PadicHodgeComparison/EtaleCohomologyComparison/PerfectoidPullbacks/ConeSectionRestriction/TraceChart.lean#L39), [`deriv_comb`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ReducesOfDetEvMEqZero.lean#L386), [`derivation_mem_span`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsTorusStableSncCharts.lean#L392) and 2 more. Descriptions are in the pack.

### Lattice vertex algebras

**R3:** Each even lattice gives a vertex operator algebra whose character is theta_L/eta^rank.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it incorrect as written. The statement omits that the lattice must be positive definite. For an indefinite even lattice, the lattice vertex algebra V_L still exists, but its graded pieces are infinite-dimensional, so it is not a VOA in the FLM sense, and theta_L does not converge. A precise statement, proposed by a model: Let L be a positive-definite even lattice of rank n. Then the lattice construction gives a simple vertex operator algebra V_L of central charge n. Its character is q^{-n/24} Σ_k dim(V_L)_k q^k = θ_L(τ)/η(τ)^n, where θ_L(τ) = Σ_{α∈L} q^{⟨α,α⟩/2} and q = e^{2πiτ}. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`thetaSummable_main`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Formalism/HermitianLattices/HermitianLatticesProofs/ThetaSummable.lean#L320). Descriptions are in the pack.

### Narain moduli space

**R4:** Even self-dual Lorentzian lattices of signature (d,d) are unique up to isometry; moduli space is O(d,d;Z)\O(d,d)/(O(d)xO(d)).

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement never says what the moduli space parametrizes: lattices embedded in R^{d,d}, or toroidal compactifications on T^d. It also leaves unclear how a lattice that is "unique" can still have a nontrivial moduli space. The uniqueness holds up to O(d,d;R) transformations of the ambient space; distinct embeddings that are not related by O(d)xO(d) rotations are physically inequivalent. A precise statement, proposed by a model: For d ≥ 1, any two even self-dual lattices in R^{d,d} are related by an O(d,d;R) transformation, so the lattice is unique as an abstract lattice up to isometry. The inequivalent embeddings, equivalently the toroidal compactifications of the closed string on T^d with metric G and B-field, are parametrized by O(d,d;Z)\\O(d,d;R)/(O(d;R)×O(d;R)), where the left quotient is by T-duality and the right quotient is by separate rotations of the left- and right-moving momenta. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (1): [`exists_finite_classes_of_forms`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/ModuliProofs/IsGoodThetaComplexClassUnitaryFullLevel.lean#L660). Descriptions are in the pack.

### Affine characters modularity

**R5:** Characters of integrable affine highest-weight modules at level k span a finite-dimensional SL(2,Z) representation.

Answer: only a lemma that a proof of it could use.

Note on the sentence above: two stronger models that checked it find it imprecise as written. The statement leaves out the normalization that makes the result true. SL(2,Z) invariance holds only for the normalized characters q^{m_λ} ch L(λ), with modular anomaly m_λ = |λ+ρ|²/(2(k+h^∨)) − |ρ|²/(2h^∨), viewed as functions of (τ,z,u) under the standard action. The bare characters do not transform covariantly under S, and the statement also does not specify untwisted affine algebras or the space on which SL(2,Z) acts. A precise statement, proposed by a model: Let ĝ be an untwisted affine Kac–Moody algebra and k a positive integer. The normalized characters χ_λ = q^{m_λ} ch L(λ) of the finitely many integrable highest-weight modules of level k span a finite-dimensional space of functions of (τ,z,u). This space is invariant under the standard SL(2,Z) action, with T acting diagonally by e^{2πi m_λ} and S given by the Kac–Peterson S-matrix. Not yet confirmed by a person of the field.

- Lemmas that a proof could use (4): [`GlobalTheory.HeckeFamilyMatrices.finiteDimensional_modularForm_cuspForm`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/OddWeightModularCuspDimensionLowerBound.lean#L1124), [`eisChi_slash_sum`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AutomorphicArithmetic/AutomorphicVarieties/IdeleGenerators/HolomorphicIrreducibility/EisChi.lean#L70), [`slash_mul_apply`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/FiniteIndexOfGammaLe.lean#L65), [`smul_of_form`](https://github.com/leanprover-community/riemann-hypothesis/blob/0ca81d6329f57a9987329221c974350bdc370e4d/src/ReciprocityTheory/ReductiveGroups/UnramifiedIntegrals/ModBasic.lean#L50). Descriptions are in the pack.
