# What the proof holds, field by field

Find your field, open its page, and read the first paragraph: it says whether the proof holds a machine-checked statement of the facts your field relies on. Or give your AI assistant the pack of your field (`packs/README.md` says how) and ask it.

Each page lists mathematical facts that the field relies on and, for each, the answer of the catalogue: a full statement, a special case, only a lemma that a proof could use, or no match found. The counts below take the weaker answer of two judging models; a theorem that a model called a full statement was read against its Lean statement. The last column counts a fact as soon as one model saw a full statement or a special case. "On the route" counts the published results that the proof relies on and that both models say the field uses itself (results) or works with the objects of (theory); see the section of that name on each page.

| Field | Facts | Full statement | Special case | Lemma only | No match found | Full statement or special case, one model enough | On the route: results, theory | Pack |
|---|---|---|---|---|---|---|---|---|
| [Cryptography, including post-quantum cryptography](cryptography.md) | 69 | 7 | 29 | 27 | 6 | 42 | 4, 61 | [`cryptography`](packs/cryptography.jsonl) |
| [Computer algebra and computational number theory](computer-algebra.md) | 30 | 4 | 16 | 7 | 3 | 23 | 19, 73 | [`computer-algebra`](packs/computer-algebra.jsonl) |
| [Quantum mechanics and mathematical physics](quantum-mechanics.md) | 30 | 2 | 7 | 11 | 10 | 17 | 6, 18 | [`quantum-mechanics`](packs/quantum-mechanics.jsonl) |
| [Quantum chemistry and molecular symmetry](quantum-chemistry.md) | 30 | 2 | 6 | 12 | 10 | 14 | 1, 2 | [`quantum-chemistry`](packs/quantum-chemistry.jsonl) |
| [Signal processing and time-frequency analysis](signal-processing.md) | 30 | 2 | 4 | 15 | 9 | 12 | 0, 3 | [`signal-processing`](packs/signal-processing.jsonl) |
| [Formal verification and computer arithmetic](formal-verification.md) | 30 | 1 | 7 | 5 | 17 | 10 | 0, 0 | [`formal-verification`](packs/formal-verification.jsonl) |
| [Algorithms and data structures](algorithms.md) | 30 | 1 | 6 | 12 | 11 | 9 | 1, 1 | [`algorithms`](packs/algorithms.jsonl) |
| [Quantum error correction](quantum-error-correction.md) | 29 | 1 | 4 | 10 | 14 | 8 | 1, 1 | [`quantum-error-correction`](packs/quantum-error-correction.jsonl) |
| [Zero-knowledge proofs and blockchain protocols](zero-knowledge.md) | 28 | 1 | 3 | 15 | 9 | 12 | 0, 0 | [`zero-knowledge`](packs/zero-knowledge.jsonl) |
| [High-energy theory](high-energy-theory.md) | 29 | 1 | 2 | 15 | 11 | 7 | 9, 28 | [`high-energy-theory`](packs/high-energy-theory.jsonl) |
| [Operations research and integer programming](integer-programming.md) | 30 | 1 | 2 | 12 | 15 | 6 | 1, 0 | [`integer-programming`](packs/integer-programming.jsonl) |
| [Image processing and tomography](imaging.md) | 30 | 1 | 1 | 14 | 14 | 9 | 0, 0 | [`imaging`](packs/imaging.jsonl) |
| [Coding theory](coding-theory.md) | 29 | 1 | 0 | 14 | 14 | 3 | 2, 1 | [`coding-theory`](packs/coding-theory.jsonl) |
| [Information theory](information-theory.md) | 30 | 1 | 0 | 11 | 18 | 2 | 0, 0 | [`information-theory`](packs/information-theory.jsonl) |
| [Numerical analysis and scientific computing](numerical-analysis.md) | 30 | 0 | 4 | 17 | 9 | 7 | 2, 1 | [`numerical-analysis`](packs/numerical-analysis.jsonl) |
| [Crystallography and solid-state physics](crystallography.md) | 29 | 0 | 3 | 20 | 6 | 11 | 3, 0 | [`crystallography`](packs/crystallography.jsonl) |
| [Economics and game theory](economics.md) | 30 | 0 | 3 | 14 | 13 | 4 | 0, 0 | [`economics`](packs/economics.jsonl) |
| [Optimization](optimization.md) | 30 | 0 | 2 | 18 | 10 | 7 | 0, 0 | [`optimization`](packs/optimization.jsonl) |
| [Quasi-Monte Carlo methods and pseudorandom numbers](quasi-monte-carlo.md) | 29 | 0 | 2 | 14 | 13 | 5 | 1, 0 | [`quasi-monte-carlo`](packs/quasi-monte-carlo.jsonl) |
| [Computational complexity and pseudorandomness](complexity.md) | 30 | 0 | 1 | 7 | 22 | 2 | 0, 0 | [`complexity`](packs/complexity.jsonl) |
| [Control theory and dynamical systems](control.md) | 30 | 0 | 1 | 17 | 12 | 3 | 0, 1 | [`control`](packs/control.jsonl) |
| [High-dimensional statistics and random matrices](high-dimensional-statistics.md) | 30 | 0 | 1 | 7 | 22 | 1 | 1, 3 | [`high-dimensional-statistics`](packs/high-dimensional-statistics.jsonl) |
| [Machine learning theory](machine-learning.md) | 30 | 0 | 1 | 13 | 16 | 5 | 2, 0 | [`machine-learning`](packs/machine-learning.jsonl) |
| [Optics and wave physics](optics.md) | 30 | 0 | 1 | 20 | 9 | 10 | 4, 2 | [`optics`](packs/optics.jsonl) |
| [Quantum computing and quantum algorithms](quantum-computing.md) | 29 | 0 | 1 | 11 | 17 | 4 | 1, 4 | [`quantum-computing`](packs/quantum-computing.jsonl) |
| [Wireless communication](wireless.md) | 30 | 0 | 1 | 16 | 13 | 5 | 0, 0 | [`wireless`](packs/wireless.jsonl) |
| [Computational geometry, computer graphics and robotics](geometry-graphics-robotics.md) | 29 | 0 | 0 | 13 | 16 | 7 | 0, 0 | [`geometry-graphics-robotics`](packs/geometry-graphics-robotics.jsonl) |
| [Network science and spectral graph theory](networks.md) | 30 | 0 | 0 | 13 | 17 | 3 | 0, 0 | [`networks`](packs/networks.jsonl) |
| [Statistical mechanics](statistical-mechanics.md) | 30 | 0 | 0 | 11 | 19 | 1 | 0, 1 | [`statistical-mechanics`](packs/statistical-mechanics.jsonl) |
| [Statistics](statistics.md) | 30 | 0 | 0 | 20 | 10 | 6 | 2, 0 | [`statistics`](packs/statistics.jsonl) |

Over the 930 facts: full statement 26, special case 108, lemma only 411, no match found 385. With one model being enough, 255 facts have a full statement or a special case.

How to read these pages:

- The pages do not say what is new. A full statement is often a textbook fact; here it has a machine-checked formal version, and the page says whether the checks found it in the base library (Mathlib).
- "No match found" is an answer too: the screening of the cards found no theorem for that fact.
- The lists of facts were drafted and reviewed by models, and signed notes of readers are printed under the item they concern. The list of a field is next to its page (`<field>_profile.json`). Every page says under "Correct or extend this page" how to send a note; it takes the identifier of the fact, what is wrong, and what it should say.
- Lemma-only results are loosely related more often than the other kinds. Start with full statements and special cases.
