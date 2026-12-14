# The proof at a glance

One page on what the Lean 4 proof of the Riemann Hypothesis contains, as Gleaner found it. Every number is in `facts.json` with its definition and source; every table named here is a file that can be loaded and filtered.

## Size

- First release: 1,062,453 declarations (825,378 theorems, 237,075 definitions) and 15,301,601 dependencies between them.
- 13.5% of the theorems are standalone: the base library (Mathlib) is enough to state them. 28.5% are standalone or need only concepts defined directly from the base library.
- Consolidated version: 569,589 theorem statements, of which 81,025 are standalone; each of these has a card with a plain-language description.

## Parts of the proof

Top-level folders of the first release. `riemann-hypothesis-first-release/atlas/folders.csv` has the same columns for the 335 folders of the second level.

| Folder | Declarations | Theorems | Standalone theorems | Theorems on the main line |
|---|---|---|---|---|
| Development | 693,769 | 566,083 | 80,153 | 446,831 |
| Formalism | 240,186 | 163,123 | 18,074 | 118,635 |
| GroundTheory | 75,280 | 55,807 | 7,221 | 34,682 |
| ReciprocityTheory | 36,434 | 27,907 | 4,058 | 23,601 |
| CompanionTheory | 11,776 | 9,453 | 1,187 | 8,513 |
| PositivityTheory | 4,744 | 2,751 | 332 | 2,133 |
| Lemmata | 251 | 245 | 211 | 222 |
| Main | 5 | 5 | 1 | 1 |
| Statements | 4 | 0 | 0 | 0 |
| Supplements | 4 | 4 | 2 | 2 |

## Main line

Starting from the main theorem, the theorems cited level by level: 51 levels, 634,620 theorems (76.9% of all). The first levels are listed by name in `riemann-hypothesis-first-release/main_line.md`.

## Concepts

128,956 concepts (definitions that the statement of another declaration needs): 2,783 are new names for something the base library can already express, 30,853 are other definitions built directly from the base library, 95,320 are built on the proof's own concepts. The 1,000 most needed are in `riemann-hypothesis-first-release/concepts_top1000.md`.

## Standalone statements by area of mathematics

Cards by top-level area of the base library; a card counts once in each area its statement touches. `riemann-hypothesis-alpoge-0ca81d6/tags/library_areas.csv` has the two-level areas and `object_tags.csv` the objects.

| Area of the base library | Cards |
|---|---|
| Algebra | 37,639 |
| Basic | 10,998 |
| Data | 10,594 |
| RingTheory | 9,352 |
| LinearAlgebra | 9,111 |
| Analysis | 6,145 |
| NumberTheory | 5,677 |
| Topology | 4,976 |
| AlgebraicGeometry | 2,414 |
| MeasureTheory | 1,768 |
| CategoryTheory | 1,763 |
| Combinatorics | 1,095 |
| Order | 1,069 |
| Logic | 464 |

## Applied fields

30 field profiles with 930 needs (mathematical facts a field relies on). Best answer per need, both judging models agreeing, after the audit of section hypotheses and the reviewed answers: full statement 26, special case 108, a lemma used to prove or apply the fact 411, no match found 385. `riemann-hypothesis-alpoge-0ca81d6/tags/field_needs.csv` has one row per need.

| Field | Needs | Full statement | Special case | Lemma | No match found |
|---|---|---|---|---|---|
| Cryptography, including post-quantum cryptography | 69 | 7 | 29 | 27 | 6 |
| Computer algebra and computational number theory | 30 | 4 | 16 | 7 | 3 |
| Quantum mechanics and mathematical physics | 30 | 2 | 7 | 11 | 10 |
| Quantum chemistry and molecular symmetry | 30 | 2 | 6 | 12 | 10 |
| Signal processing and time-frequency analysis | 30 | 2 | 4 | 15 | 9 |
| Formal verification and computer arithmetic | 30 | 1 | 7 | 5 | 17 |
| Algorithms and data structures | 30 | 1 | 6 | 12 | 11 |
| Quantum error correction | 29 | 1 | 4 | 10 | 14 |
| Zero-knowledge proofs and blockchain protocols | 28 | 1 | 3 | 15 | 9 |
| High-energy theory | 29 | 1 | 2 | 15 | 11 |
| Operations research and integer programming | 30 | 1 | 2 | 12 | 15 |
| Image processing and tomography | 30 | 1 | 1 | 14 | 14 |
| Coding theory | 29 | 1 | 0 | 14 | 14 |
| Information theory | 30 | 1 | 0 | 11 | 18 |
| Numerical analysis and scientific computing | 30 | 0 | 4 | 17 | 9 |
| Crystallography and solid-state physics | 29 | 0 | 3 | 20 | 6 |
| Economics and game theory | 30 | 0 | 3 | 14 | 13 |
| Optimization | 30 | 0 | 2 | 18 | 10 |
| Quasi-Monte Carlo methods and pseudorandom numbers | 29 | 0 | 2 | 14 | 13 |
| Computational complexity and pseudorandomness | 30 | 0 | 1 | 7 | 22 |
| Control theory and dynamical systems | 30 | 0 | 1 | 17 | 12 |
| High-dimensional statistics and random matrices | 30 | 0 | 1 | 7 | 22 |
| Machine learning theory | 30 | 0 | 1 | 13 | 16 |
| Optics and wave physics | 30 | 0 | 1 | 20 | 9 |
| Quantum computing and quantum algorithms | 29 | 0 | 1 | 11 | 17 |
| Wireless communication | 30 | 0 | 1 | 16 | 13 |
| Computational geometry, computer graphics and robotics | 29 | 0 | 0 | 13 | 16 |
| Network science and spectral graph theory | 30 | 0 | 0 | 13 | 17 |
| Statistical mechanics | 30 | 0 | 0 | 11 | 19 |
| Statistics | 30 | 0 | 0 | 20 | 10 |

## Published results that the proof names

The namespace `GlobalTheory.Published` holds 460 named propositions: each gives a name to a statement, usually a result from the literature. For 190 of them a theorem of the proof has exactly this statement, 207 more are the conclusion of a theorem with hypotheses, and a main result depends on 252. `riemann-hypothesis-first-release/published/statements.md` lists them with a title, the authors when the name carries them, and the area; the folder `PublishedTheorems` has 7,343 declarations in 58 subfolders (`published/folders.csv`).

## Looking things up

- `python scripts/gleaner_query.py search "<plain words>"` searches the cards and the needs of the fields.
- `python scripts/gleaner_query.py fact <words>` returns a number with its definition and source.
- `riemann-hypothesis-first-release/atlas/most_used_standalone.csv` lists the 500 standalone theorems that most declarations use.
