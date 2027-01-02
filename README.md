# Gleaner: a searchable catalogue of what a large AI-written proof leaves behind

![Three steps with Gleaner: search in plain words, find Hadamard's inequality, and take it out as a Lean file of 25 lines that compiles.](docs/figures/search_and_take.png)

Gleaner is an open-source tool and release procedure that turns a large artifact written by an artificial intelligence (AI) system, such as a machine-checked proof of tens of millions of lines, into a searchable catalogue. For every theorem that can be stated with the public library alone, the catalogue records what the theorem says in plain words, where it is, what else must come along to use it elsewhere, whether the public library already has it, and which applied fields rely on the fact. Gleaner asks the authors of the artifact to write nothing more: the answers come from the checker and the dependency record that the artifact already carries, and from language models where language is needed.

The first case is the Lean 4 proof of the Riemann Hypothesis released on 20 November 2026 by Levent Alpöge together with Claude. Its first release has 175,187 files and 1,062,453 definitions and theorems, and the files hold no comment of any kind. The catalogue of this case holds a card for each of 81,025 theorems.

| | |
|---|---|
| Paper | Gleaner: A Searchable Catalogue of What a Large AI-Written Proof Leaves Behind, [arXiv:2612.18066](https://arxiv.org/abs/2612.18066) |
| Catalogue of the case | [gleaner-project/riemann-hypothesis-cards](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards) on Hugging Face |
| Tables of the first release | [gleaner-project/riemann-hypothesis-first-release-core](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-first-release-core) on Hugging Face |
| Code | this repository, Apache License 2.0; data under CC BY 4.0 |

## Start here

| You are | Your question | Start here |
|---|---|---|
| A researcher or engineer in an applied field: cryptography, control, coding theory, quantum computing and 26 more | Does the proof hold anything that my field relies on? | [Results by field](results/riemann-hypothesis-alpoge-0ca81d6/fields/README.md): open the page of your field and read its first paragraph |
| The same, working with an AI assistant | The same, with follow-up questions | Give the assistant [the guide to the packs](results/riemann-hypothesis-alpoge-0ca81d6/fields/packs/README.md) and the two files of your field, `<field>.needs.json` and `<field>.jsonl`, and ask |
| A mathematician, for example a number theorist | How does the proof reach its conclusion, and which published results does it use? | [The main line](results/riemann-hypothesis-first-release/main_line.md), [the named published results](results/riemann-hypothesis-first-release/published/statements.md), [the 1,000 most used concepts](results/riemann-hypothesis-first-release/concepts_top1000.md) |
| A person who works in Lean | Has the lemma I need already been proved, and can I take it? | The commands below: search, read the Lean statement, take the theorem out with its proof |
| A person whose Lean project assumes a fact with `axiom` | Is the fact already proved? | `python scripts/gleaner_axioms.py <folder of your project>`, and [a case](examples/close-an-axiom/README.md) where it was |
| A maintainer of Mathlib | Which facts does the proof use again and again that the checks did not find in Mathlib? | [Theorems not found in Mathlib, most used first](results/riemann-hypothesis-alpoge-0ca81d6/library_gaps.md) |
| An AI agent | Where is what, and how do I query it? | [`llms.txt`](llms.txt), [`AGENTS.md`](AGENTS.md), [`results/facts.json`](results/facts.json), the MCP server `scripts/gleaner_mcp.py` |
| A team that releases a large AI artifact | How can others use what my artifact holds besides its main result? | [Run Gleaner on your own artifact](#run-gleaner-on-your-own-artifact) and [the release checklist](#the-release-checklist) |
| A reader new to all of this | What is this about? | [The proof at a glance](results/ATLAS.md) and the introduction of the paper |

The first two commands need Python and nothing else. The third needs a built copy of Mathlib at the commit of the catalogue.

```bash
python scripts/gleaner_query.py search "determinant bounded by the product of row norms"   # find a theorem; says so when nothing matches well
python scripts/gleaner_query.py statement det_norm_le_prod_rows                           # read its Lean statement
python scripts/gleaner_take.py https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/0ca81d6329f57a9987329221c974350bdc370e4d/src \
    Lemmata/DetNormLeProdRows/DetNormLeProdRows.lean 14 --mathlib mathlib4 --out Taken.lean   # take it out with its proof
```

The first command finds Hadamard's inequality, which the proof states under the name `det_norm_le_prod_rows` without a description. The third command fetches the one source file it needs, writes the theorem with its own proof into a Lean file of 25 lines that imports Mathlib alone, and reports that the file compiles.

## What the catalogue of the case holds

Every number below is in [`results/facts.json`](results/facts.json) with its definition, its source file and the script that computed it. The first version of the paper describes version 1.0.0 of the data; [CHANGELOG.md](CHANGELOG.md) says what has changed since.

| Question of a reader | Answer on the case |
|---|---|
| What is in the proof? | 1,062,453 declarations: 825,378 theorems and 237,075 definitions, with 15,301,601 dependencies between them. 111,239 theorems (13.5%) can be stated with Mathlib alone |
| Which theorems can I use alone? | 81,025 theorems of the consolidated version compile against Mathlib alone, one card each. For 58,143 of them the proof needs only Mathlib as well, and Lean reports no axiom for them beyond its three standard ones. Of 300 taken out at random, all 300 compile in a file of their own |
| Does Mathlib already have it? | Library search or one step of automation obtains 7,621 statements (9.4%) from Mathlib. A deeper lookup on 290 cards certified 72 by a proof that compiles |
| What does it say? | A description in plain words on every card. On a random sample of 500, a model of another vendor judges 99.4% faithful to the statement, with the conditions that the Lean file declares before it |
| Does my field use it? | 930 facts that 30 applied fields rely on, each with an answer: 23 full statements in 12 fields, 17 of them checked in Lean by a bridge, 90 special cases, 431 lemmas only, 386 no match found. Cryptography has 6 full statements, among them Hadamard's inequality, Minkowski's first theorem and the Kronecker-Weber theorem |
| How does the proof reach its conclusion? | The main line holds 634,620 theorems in 52 levels; the first six levels hold 13 theorems. The proof names 460 published results, and its five main results use 252 of them |
| How do I find a theorem? | With short queries written from 100 random statements, search by meaning ranks the target first for 78% and among the first ten for 95% |
| What does it cost? | Building the whole catalogue costs about 200 US dollars. The first step needs no language model and runs in 105 seconds on a laptop |

The theorems that can be taken out alone are mostly textbook facts, which now exist in a checked formal version. The new mathematics of the proof lies near the main theorem and carries many concepts of the proof; for it the catalogue is a way in, through the main line, the descriptions of the concepts and the list of published results. The catalogue records whether the checks found a fact in Mathlib; it does not judge whether a result is new.

## How Gleaner works

Each step answers a question of a reader and writes the answer on the card of the theorem. Gleaner needs four things from an artifact: its named items, which we call declarations; the dependencies between them, which the checker records; the checker itself; and the public library the artifact builds on, which we call the base library. For a Lean proof the base library is Mathlib; for a code base it is the standard library of the language with the third-party libraries in common use.

| Step | Question of a reader | Who gives the answer | Scripts |
|---|---|---|---|
| 1. List | What is in the artifact, and what must come along with an item? | computation on the dependencies; no language model | `gleaner_core.py`, `carry_cost_from_graph.py`, `compile_check_statements.py` |
| 2. Check | Can the item really be used alone, and does the base library already have it? | the checker: compile against the base library alone, put the proof back, library search, one step of automation; a deeper lookup by a model counts only when the checker compiles its proof | `compile_check_statements.py`, `proof_check.py`, `overlap_check.py`, `lookup_library.py`, `gleaner_take.py` |
| 3. Describe | What does the item say? | a language model writes, a model of another vendor checks | `describe_with_conditions.py`, `describe.py`, `describe_main_line.py` |
| 4. Tag | Does my field use it? | from the field: lists of the facts each field relies on, matched by two small models, every match that counts judged by stronger models against the Lean statement; from the artifact: the published results, the main line and the concepts, linked to fields by two models | `field_profile.py`, `field_bridge.py`, `check_needs.py`, `referee.py`, `route_fields.py` |
| 5. Index | How do I find it? | cards, a page and a pack for each field, search by words and by meaning, entry files for AI agents | `make_cards.py`, `make_field_pages.py`, `make_field_packs.py`, `gleaner_query.py`, `make_agent_files.py` |

The first step alone needs only two tables, the declarations and the dependencies, and yields a report that can be released with the artifact. The later steps add fields to the same cards. [docs/spec.md](docs/spec.md) gives the rules of every step, the fields it writes and the requests it sends to models; the paper gives the reasons for the design.

## How Gleaner relates to other resources

Several resources describe the same proof or serve the same readers. They answer different questions, and Gleaner uses several of them as inputs.

| Resource | What it holds | What a reader uses it for | Relation to Gleaner |
|---|---|---|---|
| The release of the proof ([alpo.ge](https://alpo.ge/)) | 175,187 Lean files that the Lean checker accepts; no licence | checking the main result; reading the source | the artifact that Gleaner catalogues; the catalogue links every card to its source line |
| Dependency graph of the first release ([winstonyin-ax/riemann-quiver-graph](https://huggingface.co/datasets/winstonyin-ax/riemann-quiver-graph), Axiomatic AI) | every declaration and every dependency of the first release | analysing the structure of the proof | input of step 1 on the first release |
| Readable edition ([lsernau/grh-lean](https://github.com/lsernau/grh-lean)) | a rewrite of the argument, 18,222 theorems and lemmas, Apache 2.0 | reading the argument | a separate version; most declarations of the first release have no counterpart in it (Takamatsu et al., arXiv:2611.38669) |
| Studies of the proof (Takamatsu et al., arXiv:2611.37167 and 2611.38669; Schiller, arXiv:2611.37492; Molnár, arXiv:2611.39024) | measurements of the versions, of which declarations can be removed, and of independent checks | understanding the versions and their verification | Gleaner adds a record per item of what a reader needs to reuse it |
| Search engines for Mathlib (LeanSearch, Lean Finder, Loogle) | search over Mathlib, by meaning or by the shape of a statement | finding a theorem of Mathlib | Gleaner applies the same methods of search to theorems that a machine wrote without documentation |
| Lean Pool (Ilin, arXiv:2609.25199) | complete formalisations under permissive licences, maintained by AI agents across versions of Lean and Mathlib | importing a complete project | Gleaner works inside one artifact, also one without a licence, item by item |
| Mining of AI-written manuscripts (Xie, arXiv:2610.17090) | new lemmas, constructions and proof mechanisms extracted from 38 families of manuscripts in natural language | reading what a release of manuscripts contains | the same aim, for a formal artifact, where the checker and the dependencies give exact answers for every item |

### Looking a result up and proving it again

Looking a result up and proving it again cost different amounts, and the difference grows with the size of the theorem. On the case we measured both.

| Task on the case | Cost per theorem in US dollars |
|---|---|
| Look up one result in the catalogue (an AI agent with the query tool) | 0.0007 to 0.0025 |
| Prove again a theorem whose proof needs only Mathlib (75 of 100 proved) | 0.035 on average |
| Prove again a theorem whose proof uses content of the proof (39 of 100 proved) | 0.066 on average, 0.17 for each theorem proved |
| Prove again a large theorem of the main line | at least about 88, extrapolated |
| Build the whole catalogue, once, for all readers | about 200 in total |

## Questions and answers

### What is Gleaner?

Gleaner is a tool and a release procedure that adds a searchable catalogue to a large artifact written by an AI system. A gleaner is a person who walks a field after the harvest and gathers the ears of grain that were left on the ground. Proving the main theorem is the harvest, the hundreds of thousands of theorems proved on the way are the ears left behind, and Gleaner gathers them.

### How large is the Lean proof of the Riemann Hypothesis?

The first release has 175,187 Lean files with 17,374,215 lines, 1,062,453 declarations and 825,378 theorems, and the main theorem depends on 634,620 of these theorems. In the consolidated version, 81,025 theorems can be stated with Mathlib alone. Each of them has a card in the catalogue, and the proofs of 58,143 of them need only Mathlib as well.

### How do I find a theorem of the proof?

Describe it in plain words. `python scripts/gleaner_query.py search "<words>"` needs only the Python standard library and says when nothing matches well. Without installing anything, the search endpoint of the Hugging Face dataset viewer takes the same words: `https://datasets-server.huggingface.co/search?dataset=gleaner-project/riemann-hypothesis-cards&config=default&split=train&query=<words>&offset=0&length=10`. AI agents can use the MCP server `scripts/gleaner_mcp.py`.

### Does the catalogue help an AI agent?

It makes the search shorter. We drew 100 theorems of the proof at random, described each in a sentence, and asked Claude Haiku 5.5 and GPT-6 Luna for a theorem that states the fact. With the entry file and the query tool they name one for 77 and 81 of the 100, after about two tool calls per question. With the Lean source and a search tool instead, they name one for 78 and 32, after about seven and eight. So Claude Haiku 5.5 finds as much either way and takes a third of the steps with the catalogue, and GPT-6 Luna takes a fifth of the steps and finds far more. An answer that names another theorem than the one drawn counts when two stronger models, which do not see how it was found, judge that it states the fact. A lookup with the catalogue costs between 0.0007 and 0.0025 US dollars. The questions, every run and every judgement are in [`results/agent_lookup_test/`](results/agent_lookup_test/summary.json), and the script is [`scripts/agent_lookup_test.py`](scripts/agent_lookup_test.py). [`results/agent_test/`](results/agent_test/summary.json) holds the smaller test of the first version of the paper, which also asks for numbers of the paper.

### Does a theorem of the catalogue fit my own problem?

The theorems were written for the proof of the Riemann Hypothesis, and their wording often differs from the wording of a field. The Poisson summation formula is an example. It relates the values of a function at the integer points to the values of its Fourier transform there. Imaging states it for smooth functions that decay fast, and the proof states it for continuous functions that satisfy two summability conditions. So after finding a theorem, a reader still has to connect it to the problem at hand.

We let an AI model play this reader. The catalogue answers 23 facts of applied fields with a full statement. Each of them was first written in Lean in the wording of its field, without a look at the catalogue. The model then had to prove it under two conditions: with Mathlib alone, and with the theorem of the catalogue at hand as well. Each fact was proved five times under each condition, with at most six attempts each time. GPT-6.2 Sol succeeds in 79% of the runs with Mathlib alone (91 of 115) and in 92% with the theorem (106 of 115). Averaged over the facts, the share rises by 13 percentage points (95% interval 0 to 28, sign-flip test p = 0.11), and the proofs cost 34% less. The gain is largest for facts that the model seldom proves by itself: the Poisson summation formula goes from none of the five runs to all five, and the Kronecker-Weber theorem from none to four.

Claude Haiku 5.5 proved each fact once under each condition, 9 of the 23 with Mathlib alone and 13 with the theorem. A special case is a pointer to where to look and does not replace a full statement: on 30 facts that have only a special case, proved once by each model, GPT-6.2 Sol proves 18 without the theorem and 19 with it, and Claude Haiku 5.5 proves 11 and 10. The facts, the runs and the proofs are in [`results/usefulness_test/`](results/usefulness_test/repeats_summary.json), and the scripts are [`scripts/usefulness_test.py`](scripts/usefulness_test.py) and [`scripts/usefulness_repeats.py`](scripts/usefulness_repeats.py).

### Can the catalogue replace an axiom in my Lean project?

Yes, when the proof holds the fact. A Lean project on JEPA world models in machine learning ([arXiv:2607.13612](https://arxiv.org/abs/2607.13612)) accepts Hadamard's inequality as an axiom, because Mathlib does not have it. `python scripts/gleaner_axioms.py <folder of the project>` lists the axioms of a project and searches the catalogue for each; here its first card has the same statement as the axiom. With the theorem in place of the axiom the project builds, and all 37 of its theorems rest on Lean's three standard axioms alone; one of them rested on the axiom before. [The case](examples/close-an-axiom/README.md) has the theorem as a file to copy, a script that repeats the case, and a text to give to an AI agent that does the same for your project.

### Does the Lean proof of the Riemann Hypothesis contain anything for cryptography?

Of 69 facts that cryptography relies on, 6 have a full statement in the proof, five from the part of the list on lattices and one from algebraic number theory: Hadamard's inequality, Minkowski's first theorem for the Euclidean norm, the covolume of a sublattice, the Gram determinant of a lattice basis, the rank of a discrete subgroup of real space, and the Kronecker-Weber theorem. A further 30 have a special case. Three facts that the literature states under the generalised Riemann hypothesis are marked on the page: the proof holds the hypothesis and not these consequences. [The page of cryptography](results/riemann-hypothesis-alpoge-0ca81d6/fields/cryptography.md) gives every fact with its answer.

### Can I use a theorem of the proof in my own Lean project?

For the 58,143 cards whose proof needs only Mathlib, `scripts/gleaner_take.py` writes the theorem with its own proof into a file that imports Mathlib alone and compiles it. On a fresh sample, 300 of 300 theorems taken out one by one compile, and 200 of 200 files taken out whole compile. The paper reports 299 of 300 for the script of version 1.0.0: the file it wrote left the Lean option `maxSynthPendingDepth` at its default, and the script now sets it to 3, the value that Mathlib and the proof are built with. The first release and the consolidated version of the proof carry no licence, so whether the text may go into a public project is for the authors of the proof to decide; the catalogue itself holds no source text.

### Which facts does the proof need that the checks did not find in Mathlib?

The checks did not find 67,976 of the theorems in Mathlib; 833 of them are used by 10 or more declarations of the proof and 13 by 100 or more. Near the top are topological properties of the adele ring of a number field: that it is Hausdorff, used by 181 declarations, second countable (174) and locally compact (91). [The list](results/riemann-hypothesis-alpoge-0ca81d6/library_gaps.md) is ordered by use. "Not found" is the result of the checks; it is a list of candidates for Mathlib, to be searched before porting.

### Are the full statements checked?

For each of the 23 needs answered by a full statement, a model wrote the need as a Lean statement and a proof that may use the theorem of the proof, which the script passes as a fixed hypothesis; Lean compiled it against Mathlib alone. For 17 needs the bridge compiles: 12 use the theorem of the proof, among them the Kronecker-Weber theorem, and 5 follow from Mathlib alone. A second model judged all 17 Lean statements faithful to the sentence of the need. [`results/runs/bridge_full_statements.jsonl`](results/runs/bridge_full_statements.jsonl) holds every Lean statement and proof; whether a statement says what the field means is for people of the field to confirm.

### Is the proof correct?

Gleaner does not judge the proof. The Lean FRO and the Mathlib Initiative stated on 21 November 2026 that the proof passes the Lean check. Each card records what we checked ourselves: that its statement compiles against Mathlib alone, whether its proof compiles with Mathlib alone, and which axioms Lean reports for it.

### Is a theorem in the catalogue new mathematics?

The catalogue does not judge novelty. It records whether the checks found the fact in Mathlib, which is a different question. The theorems that can be taken out alone are mostly textbook facts; the new mathematics lies near the main theorem.

### What did the proof cost to produce, and what did the catalogue cost?

From public figures we estimate that producing the proof took up to about 1,700 megawatt-hours of electricity, the yearly electricity of about 160 US households; the paper gives the method and every input, and `results/runs/energy_estimate.json` holds the inputs. Building the catalogue costs about 200 US dollars in model calls and cloud computation, once, for all readers.

### What does it cost to run Gleaner on another artifact?

The first step needs no language model, no graphics processor and no account; on the case it ran in 105 seconds on a laptop for a million declarations. All steps together cost about 200 US dollars on the case, of which 120 are for the descriptions. [results/runs/costs.json](results/runs/costs.json) gives the cost of each step with its unit and its price per unit, from which the cost on another artifact can be estimated.

### Does Gleaner work on things other than proofs?

The framework needs declarations, dependencies, a checker and a base library, and nothing that is special to mathematics. We ran the first step on a code base that AI agents wrote, [`ComposioHQ/agent-orchestrator`](https://github.com/ComposioHQ/agent-orchestrator): of its 300 functions, 155 have a signature that needs only types of the language and of third-party libraries. The results are in [results/agent-orchestrator-3028cff](results/agent-orchestrator-3028cff/report.md).

## Run Gleaner on your own artifact

The core of Gleaner, step 1, is one command. It needs Python 3.9 or later and three packages.

```bash
pip install duckdb numpy scipy        # or: pip install -r requirements.txt
python scripts/gleaner_core.py examples/tiny/version.json examples/tiny/declarations.csv \
    examples/tiny/edges.csv out
```

The example has eight declarations and runs in a second. `out/report.md` then says how many of them are standalone, what each one has to carry along to be reused, and which belong together. For your own artifact, write the version record (`version.json`: repository, commit, toolchain, base library, main results, licence) and supply two tables: the declarations, and the dependencies between them. The columns are listed at the top of `scripts/gleaner_core.py`. [`requirements.txt`](requirements.txt) lists the packages of every step. Without a dependency graph, `scripts/compile_check_statements.py` decides with the Lean compiler which statements need the base library alone, without building the artifact.

### The release checklist

A team that releases a large AI artifact makes the catalogue cheaper to build and more useful by releasing the following with it: a licence, without which others may publish only names, places and their own descriptions; the exact version and the names of the main results; the dependencies, so that the first step needs no compilation; the place where results from the literature are stated; the computation that was used; and a place and a format for corrections.

## Reproduce the results of the case

On the first release, from the published dependency graph. Requirements: Python 3.9 or later with `duckdb`, `numpy` and `scipy`, 8 GB of memory, and the three tables of the graph (435 MB to download).

```bash
B=https://huggingface.co/datasets/winstonyin-ax/riemann-quiver-graph/resolve/main
for f in declarations edges members; do curl -L -o $f.parquet $B/$f.parquet; done
python scripts/gleaner_core.py results/riemann-hypothesis-first-release/version.json \
    declarations.parquet edges.parquet out --members members.parquet
```

The run writes `entries.csv`, `groups.csv`, `summary.json`, `coverage.json` and `report.md`. It was run on two machines with different versions of Python and of the packages, and `entries.csv` came out identical byte for byte.

On the readable edition, from source. Requirements: Python 3.9 or later, [elan](https://github.com/leanprover/elan) for Lean, and about 10 GB of disk space for Mathlib and its build cache.

```bash
git clone https://github.com/lsernau/grh-lean
git -C grh-lean checkout 72fead1
git clone https://github.com/leanprover-community/mathlib4
git -C mathlib4 checkout 56a005855ea17e0b0958f73ec801ae140b0a1679
(cd mathlib4 && lake exe cache get)
python scripts/enumerate_declarations.py grh-lean/grh/src declarations.csv
python scripts/compile_check_statements.py grh-lean/grh/src mathlib4 work compile_check.csv
python scripts/build_catalogue.py declarations.csv compile_check.csv catalogue.csv standalone_statements.csv
```

The steps that use language models are run with the scripts named in the table above. The scripts call the models through OpenRouter, with the key in the environment variable `OPENROUTER_API_KEY`, and [docs/spec.md](docs/spec.md#models) lists the model of each step. The requests sent to the models are given word for word in an appendix of the paper, the cost of each step is in `results/runs/costs.json`, and the records of the runs that the paper reports are the other files of `results/runs/`.

The facts file is made from the data with `python scripts/make_agent_files.py`, which also writes `llms.txt`, `AGENTS.md` and `results/ATLAS.md`. The counts of the source, the identical statements and the classes for proving again come from `scripts/count_source.py`, `scripts/duplicate_statements.py` and `scripts/reprove_classes.py`.

## Repository layout

```
docs/       specification, related work, how to review
scripts/    the steps of Gleaner, the query tool, the take-out script and the MCP server
examples/   a case where the catalogue replaces an axiom of another project, a small dependency graph to try the core on, and the two tables of a code base
profiles/   the facts that 30 applied fields rely on, one file per field
results/    one folder per analysed version, the facts file, the proof at a glance, and runs/ with the costs, the run records and the figures of others that the paper uses
requirements.txt  the Python packages of each step; the query tools need none
```

## Community

We see the catalogue as the start of a shared resource, and we hope to build it together with the people who use it. We hope that many people will take part, and that together we make these catalogues richer and more reliable than one group could. The facts that a field relies on do not depend on one proof: once people of a field have put their list in order, every proof that is released is answered against it. Catalogues of different proofs have one format and can be searched together, so with each proof the joint catalogue comes closer to a library that everyone shares. The facts for which no match was found form a list of what the fields need and the proofs do not hold, which AI proving systems and people can take as a target.

Everyone is welcome to take part. The descriptions and the answers for the fields were written by language models, and people who know a field or know Lean see what the models miss.

- **Review the page of your field:** Is each fact stated correctly? Is an important fact of the field missing?
- **Check an answer:** Is a theorem that is listed as a full statement of a fact really one, read against its Lean statement?
- **Correct a description** that misstates a theorem.
- **Name the Mathlib declaration** for a theorem that the checks did not find in Mathlib.
- **Add a field:** propose the list of facts for a field that is not among the 30.
- **Run Gleaner on another proof** and share its catalogue.
- **Tell us what you looked for and did not find.**

A contribution is one note with three things: what it is about (for example `control R5`, the identifier of a fact on the page of a field), what is wrong or missing, and what it should say. Send it by [opening a discussion](https://huggingface.co/datasets/gleaner-project/riemann-hypothesis-cards/discussions/new) on the dataset on Hugging Face or by [opening an issue](https://github.com/gleaner-project/gleaner/issues/new/choose) in this repository, whichever is easier for you. A maintainer adds the note to the record with your name, and the page of the field then prints it under the fact. A correction or a review is small, has a fixed format and is recorded with a name, a date and a reason; a later correction does not overwrite the earlier record. [CONTRIBUTING.md](CONTRIBUTING.md) says how to report a correction, extend the list of facts of a field, or review a sample, and [docs/review.md](docs/review.md) gives the format of a review.

**Working with us on the papers:** Gleaner will have further versions and follow-up papers, for example on the catalogues of other proofs and on the lists of the fields. People who make a substantial contribution to that work, such as putting the list of a field in order, building the catalogue of another proof, or improving the framework, are invited to join as co-authors. Every contributor is named in the record and acknowledged.

## Citation

If you use Gleaner or its data, please cite the paper, [arXiv:2612.18066](https://arxiv.org/abs/2612.18066); [CITATION.cff](CITATION.cff) has the same entry.

```bibtex
@misc{shen2026gleaner,
  title         = {Gleaner: A Searchable Catalogue of What a Large AI-Written Proof Leaves Behind},
  author        = {Shen, Keyao and Shi, Junzhe and Gan, Yuan},
  year          = {2026},
  eprint        = {2612.18066},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI},
  url           = {https://arxiv.org/abs/2612.18066}
}
```

## Licence

The code is licensed under the Apache License, Version 2.0; see [LICENSE](LICENSE). The data that Gleaner produces (cards, descriptions, tags and the result tables under `results/`) is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), except for the third-party material listed below.

## Third-party material

`results/grh-lean-72fead1/standalone_statements.csv` contains statement and docstring text from `lsernau/grh-lean`, Copyright 2026 Anthropic, PBC, licensed under the Apache License, Version 2.0. The upstream licence and notice are included in that folder.

The original release and the consolidated version of the proof carry no licence. For those versions this repository publishes names, locations and derived fields only, and no source text.
