# Imaging and tomography: domain review (2026-12-29)

**Contributor:** Anas Bedraoui, Postdoctoral Fellow
Human Genetics Department, College of Sciences, University of Texas Rio Grande Valley, Brownsville, TX, USA
ORCID: 0000-0003-4069-5575

**Provenance:** OpenAI ChatGPT assisted in drafting this technical audit, inspecting the pinned Lean statements, identifying candidate corrections, implementing numerical examples and running the CPU checks. Anas Bedraoui subsequently confirmed personal review of the findings and agreed to publish the notes under his name. The 30 concise reviewer notes have been added to `fields/reviews.csv`; original model answers remain unchanged. Proposed corrections have empty maintainer status fields. No unlicensed Lean source is reproduced: only declaration names, links and newly written mathematical explanations.

## Scope and findings

- All **30 existing imaging needs** assessed in the project review-sample format; 16 have proposed corrections or explicit qualification, 14 are retained with reasoning. A "no" includes an ambiguous convention or missing hypothesis, not necessarily a false mathematical theorem. Existing automated flags are explicitly distinguished from additional issues.
- All four published full/special-case need–theorem links checked against the actual source declaration at `0ca81d6329f57a9987329221c974350bdc370e4d`. The two declarations named `poisson` are distinguished by full path. All four relation classes are retained. This is source inspection, not compilation of a new Lean proof. Lemma-only and one-model-only matches were not independently adjudicated.
- The one-dimensional Schwartz Poisson summation theorem exists in the project's **pinned** Mathlib base commit `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`, not merely on current main. This does not prove the full multidimensional result identical or novel.
- Two missing facts are proposed for statistical emission tomography: convex Poisson likelihood with explicit identifiability conditions, and sensitivity-normalized full EM. Neither is claimed to have been found in the proof. The review is about mathematical applicability, not clinical validation or patient data.

### Particularly consequential issues

1. **A5:** there is a uniqueness-versus-stability distinction. For compactly supported objects, exact projections over a nonempty open angle interval uniquely determine the object: Fourier slice plus real-analytic continuation. Finite angles and noncompact support are different. This confirms an existing flagged issue; the peer-reviewed 2026 inverse-problems reference supports the distinction.
2. **A3:** with smooth, rapidly decreasing projection data, the backprojection may not be L2. For angularly constant Gaussian data in two dimensions it has a lower bound proportional to the inverse radius. The square-integral therefore diverges logarithmically. The finite duality pairing against Schwartz objects is the unambiguous formulation.
3. **C4:** the discrepancy parameter need not exist under the displayed condition. Already with identity operator, noise level one, tau two and data norm 1.5, the residual never attains two. The necessary upper-end condition is data norm greater than tau times the noise level, not merely greater than the noise level.
4. **D5:** the heat equation on all of Euclidean space needs a bounded-solution or related growth condition. Otherwise the nonzero Tychonoff solution with zero initial conditions contradicts the claimed maximum principle.
5. **R3:** degree-indexed decay and sorted rank-indexed decay differ because of multiplicity. On the weighted 2D disk, at degree m there are m+1 modes with singular value proportional to (m+1)^(-1/2); cumulative multiplicity is quadratic in m. The sorted exponent is consequently -1/4 instead of -1/2. This is not a claim about arbitrary discretizations, geometries, or measures.
6. **R1/R4:** replace an incomplete angular sampling formula and separate the conditions and measured rates of ISTA, FISTA and primal-dual methods.
7. **C5:** the unit-step condition with operator norm at most one is safe. The endpoint that can oscillate is step times squared norm equal to two, not one.

## Files and reproducibility

- `imaging_needs_review.csv`: review worksheet corresponding to all original IDs; contains proposed precise statements and rationale.
- `imaging_answers_review.csv`: four relation reviews, with source links and explanations in the project format.
- `proposed_missing_facts.csv`: two candidate needs; their proposed IDs do not imply they were already included.
- `check_examples.py`: 14 deterministic CPU unit tests supporting selected examples, not a formal proof of every theorem. Includes Gaussian normalization and aliasing, finite angle nullspace, rank multiplicities, incorrect regularization conditions, Poisson Hessian and full EM likelihood monotonicity. Tested using NumPy 2.3.5 and SciPy 1.17.0.
- `results/riemann-hypothesis-alpoge-0ca81d6/corrections.csv`: append-only proposed corrections, including the new needs and a pinned library overlap pointer. Maintainer fields are blank.

From repository root:

```sh
python docs/reviews/imaging-2026-12-29/check_examples.py
python scripts/make_agent_files.py --no-parquet
python scripts/check_release.py
```

## Evidence and sources

Original theorem citations in the profile are retained as foundational references. The following specifically support the revised statements and scope; the mathematical arguments in the worksheet are written independently.

- Limited-angle uniqueness and instability: [The method of the approximate inverse for limited-angle CT (2026)](https://doi.org/10.1088/1361-6420/ae5844).
- [Natterer, The Mathematics of Computerized Tomography, Chapter III: Sampling and Resolution](https://doi.org/10.1137/1.9780898719284.ch3).
- [Sharafutdinov, Radon Transform on Sobolev Spaces (2021)](https://doi.org/10.1134/S0037446621030198); weighted identity is explicitly derived in A6 instead of assuming equality for every choice of Sobolev norm.
- [Klemelä and Mammen, Empirical risk minimization in inverse problems (2010)](https://doi.org/10.1214/09-AOS726), Radon example: degree-indexed SVD; multiplicity argument in R3.
- [Tikhonov regularization method for identifying the space-dependent source for time-fractional diffusion equation in cylindrical symmetric domain (2020)](https://doi.org/10.1186/s13662-020-2542-9), Lemma 4.1 on discrepancy parameter existence.
- [MIT mathematics lecture notes, global maximum principle and Tychonoff example](https://math.mit.edu/classes/18.306/WWW2017/Notes/LectureTopics306.pdf); this is a mathematical reference, not a newly published research paper.
- [Beck and Teboulle, FISTA (2009)](https://doi.org/10.1137/080716542); [Chambolle and Pock, A first-order primal-dual algorithm (2011)](https://doi.org/10.1007/s10851-010-0251-1).
- [Shepp and Vardi, Maximum likelihood reconstruction for emission tomography (1982)](https://doi.org/10.1109/TMI.1982.4307558); [Attenuation Pre-Correction in Iterative PET Image Reconstruction: What is the Statistical Cost? (2026)](https://doi.org/10.1109/trpms.2026.3738670) emphasizes that pre-correction can invalidate a Poisson noise model. The explicit objective here refers to independent, uncorrected count data with known additive background.
- [Mathlib base, PoissonSummation.lean, pinned commit](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/Fourier/PoissonSummation.lean#L215).

No claim is made that all mathematical issues were previously unknown to Gleaner's automated checks, that the proof catalogue is incorrect generally, or that a particular contribution automatically establishes co-authorship.
