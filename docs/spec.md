# Gleaner specification

This document states the rules of Gleaner precisely enough to run every step again and to compare catalogues made by different people. The paper gives the reasons for the design and the results on the case study; the README says how to run the scripts.

A catalogue is made in five steps. Each step answers a question of a reader and writes the answer into fields of the same records, the cards.

| Step | Question of a reader | What the step writes | Scripts |
|---|---|---|---|
| 1. List | What is in the artifact, and what must come along with an item? | the version record, one row per declaration with its statement set and proof set, groups, concepts, the main line and the named statements | `gleaner_core.py`, `carry_cost_from_graph.py`, `enumerate_declarations.py`, `published_statements.py` |
| 2. Check | Can the item be used alone, and is it in the base library? | whether a statement compiles against the base library alone, whether its proof does too, the axioms, hypotheses written elsewhere, the overlap with the base library and the deeper lookup | `compile_check_statements.py`, `run_on_modal.py`, `proof_check.py`, `audit_section_hypotheses.py`, `overlap_check.py`, `lookup_library.py`, `lookup_compile.py`, `gleaner_take.py` |
| 3. Describe | What does the item say? | a description in plain language and its check by a second model | `describe_with_conditions.py`, `describe.py`, `describe_statements.py`, `describe_main_line.py` |
| 4. Tag | Does my field use it? | object tags and library area; the answers for the needs of each applied field; the links from the route of the proof to fields | `make_cards.py`, `field_profile.py`, `check_needs.py`, `field_bridge.py`, `referee.py`, `route_fields.py` |
| 5. Index | How do I find it? | the card file, search by words and by meaning, the page and the pack of each field, the entry files for AI agents and the facts file, the coverage report | `make_cards.py`, `search_cards.py`, `search_index_on_modal.py`, `make_field_pages.py`, `make_field_packs.py`, `make_agent_files.py`, `gleaner_query.py`, `gleaner_mcp.py` |

Step 1 is the core. It needs the declarations and their dependencies and no language model, and it yields a report that can be released with the artifact. Steps 2 to 5 add fields to the same cards, and each may be run on a part of the entries. A field whose step was not run for an entry is absent from its card, and the coverage report states which steps were run and on which entries.

Two kinds of rule are used. Measurement rules (what counts as standalone, what a set contains, what is reported) are fixed. Lists, vocabularies and requests to models carry a version in the file or the script that holds them. Every declaration stays in the catalogue; the rules decide the fields attached to it.

An entry is one declaration of the artifact. The fields of a card and their definitions are in `schema.json` next to the card file.

## Step 1, list

### Version record

| Field | Content |
|---|---|
| `artifact` | Short identifier, used as prefix of every card identifier |
| `repository`, `commit` | Where the artifact is and the exact commit |
| `version_kind` | `first release`, `consolidated`, or `rewrite` |
| `toolchain` | Compiler version |
| `base_library`, `base_commit` | The public library and its commit |
| `main_results` | Names of the declarations that state the headline results |
| `licence` | The licence of the artifact, or `none` |
| `sources` | Data published by others that a step uses (a dependency graph, a build cache): where it was obtained and its licence |
| `kinds_with_a_body` | Optional, for artifacts that are not Lean proofs: the kinds of unit that have a statement and a separate body, such as `function` for a code base. These units are counted as theorems, every other unit as a definition. For a Lean artifact the field is absent and the kinds are `theorem` and `lemma` |

The record is stored as `version.json` next to the catalogue.

### Entries

- An entry is one declaration of the artifact: a theorem or lemma, or a definition. Definitions include functions, abbreviations, structures, classes, inductive types and instances.
- An entry is identified by `artifact`, `commit` and the full name of the declaration. File and line range are stored with it.
- Declarations that the compiler generates for another declaration (auxiliary proofs, match helpers, equation lemmas) are not entries. What they mention is credited to the declaration they belong to. Fields and constructors of a structure are counted with the structure.
- Every entry has the fields `kind`, `private`, `has_doc`, `is_instance`.
- With a dependency graph, every entry also has `used_by` (how many declarations mention it) and `used_by_main` (whether a main result depends on it, directly or through other declarations).
- A run from source only lists theorem and lemma statements. Lines inside comments are not declarations.

### Dependency graph

- Nodes are the entries. Declarations of the base library and of the language core are not nodes; a reference to them ends there.
- There is a statement edge from `d` to `x` when the type of `d` mentions `x`, and a body edge when the value or the proof of `d` mentions `x`. Both are read from the elaborated terms, not from the source text.
- The graph may be extracted by any tool that reads compiled output, or taken from a published data set. The source of the graph is recorded in the coverage report.

### Statement set, proof set, carry cost

For an entry `d`:

- `statement_set(d)`: begin with the targets of the statement edges of `d`. For every member `x` that is a definition, add the targets of the statement edges and body edges of `x`. For every member `x` that is a theorem, add the targets of the statement edges of `x`. Repeat until no member is added. `d` itself is not a member. For a definition `d`, begin with the targets of both its statement edges and its body edges.
- `proof_set(d)`: begin with the targets of the statement edges and body edges of `d`. For every member, add the targets of its statement edges and body edges. Repeat until no member is added.

Fields: `statement_carry` and `proof_carry` (sizes of the sets), `proof_carry_lines` and `proof_carry_files` (source lines and files the proof set covers, counting whole declarations). The members of a set are listed on the card when the set has at most 30 members. A set with more than 3,000 members is not enumerated, and its size is recorded as more than 3,000.

An entry is **standalone** when `statement_carry` is 0.

### Fields that follow from the two sets

| Field | Definition |
|---|---|
| `proof_uses` | For a theorem: the number of theorems of the artifact that its proof mentions directly. Their names are in `proof_uses.csv`. This is the outline of the proof |
| `base_definitions_only` | 1 when the statement set is not empty, has at most the group cap of members, and every member is a definition whose own statement set is empty. Such a statement can be written elsewhere by copying those definitions |

`splits.csv` sorts the standalone theorems by the size of the proof set (`empty`, `1 to 10`, `larger`) and by their own length in source lines (`at most 9 lines`, `10 to 29 lines`, `30 lines or more`). A theorem with an empty proof set is a ready exercise for a prover: statement and reference proof depend on the base library alone.

### Groups

- A group is the set of entries with the same non-empty `statement_set`. The members of that set are the anchors.
- A group is identified by `artifact`, `commit` and a hash of the sorted anchor names.
- A group card is issued for every group with at least 2 members. It lists the anchors, the members, the kinds of the anchors, and `anchor_lines`, the source lines the anchors cover. The statement set of an anchor lies inside the anchors, so the anchors are all that has to come along with the statement of a member.
- Groups are computed for statement sets of up to 30 members.

### Concepts

A concept is a declaration of the artifact that is not a theorem and that belongs to the statement set of another declaration. `dependents` of a concept is the number of declarations whose statement set, of at most the group cap of members, contains it. `concepts.csv` lists the concepts with kind, location, `dependents`, their own `statement_carry` and `used_by_main`, ordered by `dependents`, then by name. A concept card adds the description of the concept and, where the check was run, `gloss_check`. The summary reports, for K = 100, 1,000, 5,000 and 20,000, how many grouped declarations have one of the K most needed concepts in their statement set. No single order of importance is defined for theorems; the quantities a reader can sort by (`used_by`, `used_by_main`, `proof_carry`, `proof_uses`, source lines) are fields.

### Main line

The main line is every theorem that a main result depends on, through statement edges and body edges. A theorem is placed on the level of its shortest distance from the main result; level 0 is the main result. `main_line.json` gives the number of theorems on each level and, for the first levels, each theorem with its module, the sizes of its statement set and proof set and how many theorems of the first levels cite it. The theorems of the first levels get descriptions (Step 3) so that a reader can follow the proof backwards from its conclusion.

### Named statements of published results

Some artifacts write the results from the literature that they rely on as named propositions: definitions whose type is `Prop`, collected in one namespace or folder. For each named proposition, `published_statements.py` records where it is, what its statement must carry along, whether a main result depends on it, and how theorems of the artifact state it:

| Status | Meaning |
|---|---|
| `exact` | a theorem has exactly this proposition as its statement |
| `conclusion` | a theorem has it as its conclusion, after hypotheses |
| `other` | theorems mention it only among their hypotheses or inside another statement |
| `none` | no theorem mentions it in its statement |

A named proposition is not a proof of the result. Whether its text matches the result in the literature is for a reader of that literature to judge.

## Step 2, check

### Standalone statements from source

Without a dependency graph, a theorem statement is standalone when all of the following hold.

1. Its skeleton (the statement with a placeholder proof, together with the `open`, `namespace`, `section`, `variable`, `universe` and notation commands of its file, and without the artifact's definitions) elaborates with the base library as the only import, at the base-library commit of the version record, with the artifact's elaboration options.
2. The compiler reports the placeholder for it and reports no error inside it.
3. It does not use a section variable tied to a definition of the artifact. A section variable is tied when its binder fails to elaborate, when its type mentions a tied variable, or when it is named in an instance binder that fails to elaborate. A name bound by the statement itself is not a section variable.

Statements written without a top-level `:=` are reported as unchecked.

When both the graph and the source-only check are available for the same artifact, the share of statements on which they agree is reported.

### The proof put back

A second pass over the standalone statements found from source. The placeholder is replaced by the original proof of the statement, taken from its top-level `:=` to the last line before the next command that starts in the first column, and Lean checks the file again (`scripts/proof_check.py`). `proof: compiles` means that the theorem with its proof depends on the base library alone, and the checked file can be used as it is. `proof: fails` means that the proof needs something else of the artifact or of the context of its file. When a proof fails, the first error that names an unknown identifier is reported before other errors.

For a theorem whose proof compiles, Lean is asked which axioms the theorem uses, and the answer is stored as `proof_axioms`, so that a reader sees whether a proof rests only on the standard axioms or on the axiom by which Lean marks an omitted proof (`sorryAx`).

### Hypotheses written elsewhere

In Lean 4 a section can declare a hypothesis with `variable` and add it to every later theorem with `include`. The hypothesis is then part of the theorem although the lines of the theorem do not show it. `audit_section_hypotheses.py` reads the sources once, follows namespaces, sections, `variable`, `include` and `omit`, and records for every card the included hypotheses in force (`section_hypotheses`). A hypothesis whose type names a definition of the artifact ties the theorem to the artifact: such a theorem is not standalone, and its card is removed and listed in `audit/removed_cards.csv`. A description is written with the hypotheses of its theorem (Step 3).

### Overlap with the base library

Run on standalone theorem statements. The placeholder proof is replaced by a tactic that tries the following in order, each with its own budget, and stops at the first that closes the statement. A tactic that exhausts its budget does not stop the next one.

| Order | Tactic | Recorded as |
|---|---|---|
| 1 | library search (`exact?`) | `closed_by = exact?` |
| 2 to 6 | `simp`, `grind`, `aesop`, `omega`, `norm_num`, one call each | `closed_by` = the tactic |

A proof that uses another entry of the same batch is set aside and the next tactic is tried, because such a proof says nothing about the base library.

Further fields:

- `library_lemmas`: the base-library theorems that the accepted proof uses, instances left out. The list is empty when hypotheses and constructors were enough.
- `text_copies`: the number of entries whose statement text is identical once the name is removed.
- `judged_search`, on a sample: the base library is searched by description with an existing search engine, and the best hits are judged as `same statement`, `close variant` or `unrelated`. The engine, the number of hits judged and the judge are recorded.

The summary field `overlap` takes one of these values: `in library` (library search closed it), `trivial` (one automation step closed it), `not found by checks`. The checks that were run are listed next to it. A catalogue names the checks whenever it reports that a result was not found in the base library.

### Deeper lookup in the base library

The overlap check recognises a fact only when the base library proves the same statement directly or in one step. For the theorems that readers care about most, a deeper lookup follows (`lookup_library.py`, `lookup_compile.py`). Its targets are the cards that answer a need of a field as a full statement or a special case.

1. The base library is searched with Loogle for declarations that mention the constants of the statement.
2. A model receives the Lean statement and the declarations found. It answers whether the base library has the fact, under which name, how the two relate (`same`, `library_is_more_general`, `library_is_a_special_case`), and gives a short proof of the statement from that declaration.
3. Lean compiles the proof against the base library alone.

A card is **certified** when the proof compiles; the match is stored as `library_match`. A declaration that exists and for which no proof compiled is a **pointer** for the reader and is not counted as a finding. The lookup can be run with more than one model; `tags/library_lookup.csv` records every answer with its model and the result of the compilation. The request is given word for word in `scripts/lookup_library.py`.

### Taking a theorem out

`gleaner_take.py` writes theorems of the catalogue as a Lean file that imports the base library alone: the namespaces, sections, `open` and `variable` commands of the source file, and the chosen theorems with their own proofs and names. It reads the source from a copy of the artifact at the commit of the version record, or from the address of the raw file, because a catalogue of an artifact without a licence holds no source text. Given a built copy of the base library, it compiles the file and reports the result. It is meant for cards whose `proof_standalone` is true. The measurement of whether taking out works is reported on a sample drawn after the script was fixed (`reuse_checks.json`).

### The base library at a later commit

The statement check can be repeated against a later commit of the base library. A card then records `passes_on`: the commits on which the statement was checked, each with the result. The scripts are deployed a second time with the other commit (`GLEANER_MATHLIB`, `GLEANER_APP` in `scripts/run_on_modal.py`).

## Step 3, describe

### Description

Every unit that has a card gets a description: one request per unit. The request depends on the unit. The model name is recorded.

| Unit | User message | System text |
|---|---|---|
| Standalone theorem | The conditions that the file declares before the theorem and that its statement uses (`variable` lines and included hypotheses), then the statement | Text 1 |
| Any other declaration: a definition, or a theorem that is not standalone | The declaration, followed by `CONTEXT`: the text of every member of its statement set, members with the smaller statement set first, each cut at 1,500 characters. A structure is given with its fields. When the statement set is not listed (more than 30 members), there is no `CONTEXT` | Text 2 |
| Group | `ANCHORS`: the description of each anchor. Then the number of members, the names of up to 20 members, and the statements of up to 8 of them, each cut at 500 characters | Text 3 |

**Conditions written earlier:** Lean lets a file declare variables and assumptions once, and every later theorem that mentions them takes them along. The lines of the theorem do not show them, so a model that sees only those lines leaves out conditions such as "p is prime". On the case study 28,288 of the 81,025 standalone theorems use such conditions. `describe_with_conditions.py` collects them by a scan of the source text, puts them before the statement, and writes, checks and stores the descriptions of the cards.

Descriptions are written in dependency order, so that the description of an anchor exists before a group needs it. A user message is cut at 14,000 characters.

Text 1:

```
The user message is the statement of a Lean 4 theorem that uses only the Mathlib library. Lines
before the statement declare variables and assumptions that the file introduces earlier; they are
part of the theorem. Write a plain-language description of what the theorem states, as a
mathematician would state it in a paper: one or two English sentences giving the hypotheses and
the conclusion. Include every assumption on the objects that changes the mathematics (for example
that p is prime, that a space is finite-dimensional or complete, that a norm is ultrametric, that
a ring is a domain); leave out assumptions that only make sense in Lean, such as decidable
equality. Say what kind of object each letter is. Use ordinary mathematical words and, where
natural, simple inline formulas; do not use Lean identifiers, do not mention Lean, the theorem's
name, type classes or coercions. If the meaning of an object is not clear, describe it by its
type. Do not add facts that the statement does not contain. Keep it to at most two sentences and
about 70 words, in plain text without dollar signs. Answer with the description only.
```

Text 2:

```
The user message gives one declaration from a Lean 4 library built on Mathlib: a theorem
statement or a definition. It may be followed by CONTEXT: other declarations of the same library
that the declaration depends on, each given by its text or by a plain-language description.
Write a plain-language description of the declaration, as a mathematician would state it in a
paper: one or two English sentences. For a theorem, give the hypotheses and the conclusion. For
a definition, say what object is defined and how.
The description must be readable by someone who has never seen this library. Where the
declaration uses a notion that is not standard mathematics, say in a few words what that notion
is; its name may appear once, in backticks, next to the explanation. If you cannot tell what
such a notion is, say that it is a notion of the library and give its name in backticks.
Use ordinary mathematical words and, where natural, simple inline formulas; do not mention Lean,
type classes or coercions. Do not add facts that the declaration does not contain. If the
meaning of an object is not clear, describe it by its type. Keep it to at most two sentences and
about 70 words, in plain text without dollar signs. Answer with the description only.
```

Text 3:

```
The user message describes a group of declarations from a Lean 4 library built on Mathlib. Every
member of the group is stated in terms of the same notions of that library, the ANCHORS. You get
a description of each anchor, the number of members, and some of the members.
Write one or two English sentences that tell a reader what this group offers: what the anchors
are, in a few words, and what kind of facts the members establish about them. The text must be
readable by someone who has never seen this library. Do not list member names; an anchor name
may appear once, in backticks. Do not add facts that are not in the input. Keep it to about 60
words, in plain text without dollar signs. Answer with the description only.
```

**Check:** A description may carry a check. A second model, from another model family, receives the unit with the full text of its anchors (for a group: the text of the anchors and the member statements) and the description, and answers with the fields below. The answer is stored as `gloss_check` together with the name of the checking model. A description that fails the check stays in the catalogue; the check is a field.

For a standalone theorem the check also receives the conditions; its request is given word for word in `scripts/describe_with_conditions.py`. For any other declaration:

```
You check a plain-language description of a declaration from a Lean 4 library built on Mathlib.
You get the declaration, the full text of the library notions it depends on, and the
description.
Answer with JSON only: {"faithful": true or false, "self_contained": true or false, "problem":
"<at most 20 words, or empty>"}.
faithful: the description states what the declaration states, with no wrong or invented content.
Leaving out technical side conditions is acceptable; a wrong hypothesis, conclusion or object is
not.
self_contained: a mathematician who has never seen this library could understand the
description; every notion that is not standard mathematics is explained in the description
itself, not only named.
```

For a group:

```
You check a short description of a group of declarations from a Lean 4 library built on Mathlib.
All members are stated in terms of the same library notions, the anchors. You get the full text
of the anchors, some member statements, and the description.
Answer with JSON only: {"faithful": true or false, "informative": true or false, "problem": "<at
most 20 words, or empty>"}.
faithful: what the description says about the anchors and the members is correct, with nothing
invented.
informative: a mathematician who has never seen this library learns from the description what
the anchors are and what kind of facts the members establish, beyond the names.
```

### Statement in standard notation (optional)

A second text for a standalone theorem: the statement typeset as in a paper. It is stored as `statement_latex` together with `statement_latex_check`, and it does not replace the description. The request that writes it:

```
The user message is the statement of a Lean 4 theorem that uses only the Mathlib library. Write the statement as a
mathematician would typeset it in a paper: one LaTeX-formatted sentence or display, with every hypothesis and the
conclusion, standard notation, no Lean identifiers and no mention of Lean. Do not add or drop hypotheses. Answer
with the LaTeX text only.
```

The request that checks it; the user message holds the statement, then the rendering:

```
You get a Lean 4 theorem STATEMENT and a LATEX rendering of it. Answer with JSON only: {"faithful": true|false,
"compiles_as_latex": true|false, "problem": "<at most 20 words, empty when both are true>"}. faithful: the
rendering has the same hypotheses and the same conclusion as the statement, nothing added and nothing dropped.
compiles_as_latex: the text is well-formed LaTeX math and prose.
```

### Descriptions of the main line and of the named statements

The theorems of the first levels of the main line and the named statements of published results get descriptions as well (`describe_main_line.py`, `describe_statements.py`). Their statements mention concepts of the artifact, so each request gives the definitions that the statement needs as context; the requests are in the scripts.

## Step 4, tag

### Object tags, library area and library search

| Field | Rule |
|---|---|
| `object_tags` | The compiler lists the base-library constants in the type of the statement. Structural constants are removed (instances, coercions, projections, logical connectives, arithmetic operators). Of the rest, the 6 that occur in the fewest entries of the catalogue are kept, the rarest first |
| `library_area` | The folders two levels below the base library in which the kept constants are defined, as below |
| `suggested_home` | The module of the base library that defines most of the kept constants |
| `library_search` | A link to a search of the base library for the declarations that mention all object tags (Step 5) |

`library_area` is computed from the modules that define the object tags of a statement. An area is the folder two levels below the base library, such as `Algebra.Ring`. Areas that hold at least a fifth of the object tags are kept, most frequent first; when none does, the most frequent one is kept. `profiles/library_area_branches.json` maps an area to a category of the arXiv mathematics list, for readers who browse by branch; an area that is not listed falls back to its top-level folder. The table is checked against the field tags of two models on the same statements, and the agreement is reported. `suggested_home` is the module that defines most of the object tags: the place in the base library where a reader would look for the statement, and a first proposal for where it could be contributed.

### Field profiles

A **field profile** is a file with the name of an applied field, its arXiv categories, a scope, a version, and a list of needs. A need has an identifier, an area, a source, and one or two sentences that state, in the words of the field, a mathematical fact that people in the field rely on. A profile does not depend on an artifact, so one profile serves every catalogue. Who wrote and who reviewed a profile is recorded in the file (`written_by`).

A profile is made as follows, and each part leaves a trace in the file (`scripts/field_profile.py`).

1. **Seeds:** The titles of the pages in the encyclopedia categories named for the field (Wikipedia), kept when the title reads like a result: it contains one of the words theorem, lemma, inequality, identity, formula, bound, law, criterion, principle, duality, reciprocity, decomposition, classification. A field without such categories has no seeds.
2. **Draft:** A model writes the needs from the scope of the field and the seeds. Every need names its source: the seed list, or a standard textbook or paper.
3. **Review:** A model from another family gives every need a verdict (`ok`, `reword` with the corrected statement, `drop`) and names up to 5 important facts that are missing. Reworded needs replace the draft, dropped needs are removed, and the added needs are marked as added by the reviewer. `profiles/<field>.draft.json` keeps the draft as the drafting model wrote it, and `profiles/<field>.json` is the list after the review, in which every need carries the verdict of the review and the list carries the counts of the verdicts.
4. **People of the field:** a review by a person of the field is recorded as described in [review.md](review.md) and printed on the page of the field.

The list of fields is `profiles/fields.json`: identifier, name, arXiv categories, scope, and encyclopedia categories for each. The request that drafts a profile; the user message names the field, its scope and the seeds:

```
You write a field profile for catalogues of machine-checked mathematical results. A field profile
lists the mathematical facts that people who work in an applied field rely on, so that a catalogue
can be searched for them.
The user message names the field, describes its scope, and lists named results taken from an
encyclopedia's categories for the field. The list may hold items that are not mathematical facts;
ignore those.
Write <number of needs> needs. Each need is one mathematical fact: a theorem, an identity, an
inequality or a classification, stated in one or two sentences with its hypotheses and its
conclusion, precisely enough that a mathematician could check whether a given theorem states it. Use
the words of the field where the field has its own. Cover the mathematics the field uses most,
across its areas. Include named results from the list where they are central to the field, and facts
that have no name. Do not include algorithms, definitions, conjectures, open problems, hardness
assumptions or empirical laws. Do not choose a fact because it is likely to be in some library.
Write formulas in plain text, without LaTeX and without backslashes.
Answer with JSON only: {"needs": [{"id": "<a letter for the area and a number, such as A1>", "area":
"<two to four words>", "need": "<the fact>", "source": "<list, when it is a named result from the
list; otherwise a standard textbook or paper: author and short title>"}]}.
```

The request that reviews a profile; the user message names the field, its scope and the needs:

```
You review a field profile: a list of mathematical facts that people who work in an applied field
are said to rely on. The user message names the field, its scope, and the needs.
For every need give a verdict. ok: the statement is mathematically correct and the field uses it.
reword: it is used in the field but stated wrongly or imprecisely; give the corrected statement.
drop: it is not a mathematical fact, it is false, the field does not use it, or it repeats another
need.
Then name up to 5 important mathematical facts of the field that the list lacks.
Answer with JSON only: {"reviews": [{"id": "<id>", "verdict": "ok" | "reword" | "drop", "need":
"<the corrected statement, only for reword>", "reason": "<at most 15 words, only for reword and
drop>"}], "missing": [{"area": "<two to four words>", "need": "<the fact>", "source": "<textbook or
paper>"}]}.
```

### Checking the sentences of a profile

A need is written as one sentence so that a catalogue can be searched for it, and a sentence can leave out a hypothesis of the theorem it names or be false as written. Two stronger models of different vendors check every need independently (`check_needs.py`): is the sentence a correct and complete theorem exactly as written, and if not, what is missing, a counterexample, and a precise statement. The answers are stored in `fields/checks/<field>.jsonl` and `.csv`. Where both models find a problem, a precise statement that one of them proposes replaces the sentence when theorems are compared with the need, and the page of the field shows the problem under the need. A need for which one model or neither gave a readable verdict is unchecked; it keeps its sentence and is matched like every other need. The request is given word for word in `scripts/check_needs.py`.

### Answers for the needs

- For every need, a model restates the need as a precise statement, a statement in the language of the artifact, and up to 8 base-library names.
- Candidates for a need are the first 5 results of a search of the catalogue. Two searches may supply candidates, and the candidates of both are judged: the default search recipe, with the need and its restatement as the query; and word search over the cards, with the need, the restated statement and the names as the query. The searches used are recorded.
- Two models from different families judge every candidate against the need as written in the profile: `direct`, `special_case`, `tool`, `background` or `unrelated`.
- Every pair of need and candidate in which at least one model answers `direct`, `special_case` or `tool` is recorded as a use tag (`tags/use_tags.csv`, the field `use` of the card) with the field, the need, the answer of each model and a reason, and a level: 1 when both models give one of these answers, 2 when one does.
- A theorem counts for a need when both models accept it, and then with the weaker of the two answers; or when a stronger model judged the pair again against the Lean statement (below); or when a person of the field reviewed it. An answer in `reviewed_answers.csv` replaces the judgement of the models for that pair, and the answer it replaces is kept.
- The answer for a need is the best answer over the theorems that count: `full statement` (from `direct`), `special case`, `lemma only` (from `tool`), or `no match found`. Every full statement and special case is judged by stronger models against its Lean statement before the answer is published.

Reported for a profile: the number of needs; the number of needs by their answer; and, as a second reading, the same counts when the acceptance of one model is enough.

The request that restates a need:

```
The user message describes a mathematical fact that practitioners of an applied field rely on, in
their words. Answer with JSON only: {"statement": "<the fact in one or two precise sentences of
mathematical language>", "lean": "<one Lean 4 theorem statement in Mathlib style for it; statement
only, no proof>", "names": [<up to 8 Mathlib identifiers such a statement would contain>]}.
```

The request that judges a candidate; the user message holds the need, then the name, the statement and the description of the candidate:

```
You decide whether a mathematical statement from a library answers a need of an applied field. You
get the NEED, a fact that people working in that field rely on, and a CANDIDATE, a statement from
the library with a plain-language description.
Answer with JSON only: {"relation": "direct" | "special_case" | "tool" | "background" | "unrelated",
"reason": "<at most 20 words>"}.
direct: the candidate states the needed fact in the generality asked for, or in greater generality.
special_case: the candidate states the needed fact under extra restrictions, or states a part of it.
tool: not the needed fact itself, but a lemma that someone proving or applying the needed fact would
use.
background: the same area of mathematics, without a specific connection to the need.
unrelated: otherwise.
```

### Judging pairs in doubt again

Two kinds of pair are judged again by a stronger model that sees the Lean statement (`referee.py`): a theorem that only one of the two small models connected to the need as a full statement or a special case; and a theorem counted as a full statement or a special case of a need whose sentence the check found imprecise or incorrect, which is compared with the precise statement. The answers are written into `reviewed_answers.csv`, the judgements they replace into `tags/referee_replaced.csv`, and every answer with its reason into `tags/referee_answers.jsonl`. The request is given word for word in `scripts/referee.py`.

Every pair that then counts as a full statement or a special case is judged by two stronger models of different vendors, which see the Lean statement and the conditions that its file declares before it (`referee.py ask-counted`). Where they differ on whether the pair counts, or on whether it is a full statement, a model of a third vendor judges it, and the middle one of the three answers counts; where they agree, the weaker answer counts. A pair for which Lean compiled a proof of the need from the theorem, with a formal statement judged faithful, is a full statement. Every answer with its reason is in `tags/referee_counted_answers.jsonl`.

### Starting from the route of the proof

The answers for the needs reach the theorems that have a card. The results that the artifact relies on and the theorems near its main result carry concepts of the artifact and have no card. This step starts from them (`route_fields.py`). For each named statement of a published result, each theorem of the first levels of the main line, and each of the most needed concepts that is a construction of the artifact and whose description passed the check, two models of different vendors name, independently, the fields that use the result itself (`result`) or work with the theory it belongs to (`theory`), each with a sentence on where the field uses it. A link counts when both models name the field; links that one model names are kept apart. Every link to a named statement carries its status in the artifact (Step 1). The request is given word for word in `scripts/route_fields.py`.

## Step 5, index

### Cards

One JSON object per line, in `cards.jsonl.gz`, and the same cards in `cards.parquet`. The fields are defined in `schema.json`; they are, in order: identity and place (`id`, `artifact`, `commit`, `name`, `kind`, `file`, `line_start`, `link`), what must come along (`statement_carry`), tags (`object_tags`, `library_area`, `suggested_home`, `library_search`), the description (`gloss`, `gloss_model`, `gloss_check`), hypotheses written elsewhere (`section_hypotheses`), the checks (`overlap`, `closed_by`, `library_lemmas`, `checks_run`, `check_note`, `proof_standalone`, `proof_axioms`, `library_match`) and the needs that the theorem answers (`use`). A statement is included in a card only when the licence of the artifact allows it; otherwise the card links to the source. `link` points to the file and lines at the commit of the version record.

A group card lists `id`, `artifact`, `commit`, `anchors`, `anchor_kinds`, `anchor_lines`, `members`, `member_count`, `gloss`, `gloss_model` and `gloss_check`.

### Card file, word search and links

- The card file is one file of JSON lines, compressed with gzip, with every entry in it. It can be read and searched with ordinary text tools.
- Word search needs no model and no GPU. A card is represented by its name, description and object tags. Text is split into words at non-letters and at changes from lower to upper case, lowercased, a final `s` removed from words longer than three letters, and common English words dropped. Cards are ranked by BM25 with k1 = 1.2 and b = 0.75. `scripts/search_cards.py` implements this.
- A card with object tags has `library_search`: a link to a search of the base library for the declarations that mention all of those constants. The default is Loogle, `https://loogle.lean-lang.org/?q=` followed by the object tags joined with a comma and a space, URL-encoded. The search runs on the current base library, so a constant renamed since the base commit gives an error or no result; on a random sample of at least 25 cards the number of queries that are answered and the number of results are reported.
- Every card has a link to the file and line of the declaration at the commit of the version record. On a random sample of at least 25 cards, the linked line is fetched and compared with the name of the declaration; the number of matches is reported.

### Default search recipe

| Part | Rule |
|---|---|
| Text that is embedded | name, statement and description of the entry, in this order |
| Embedding model | An off-the-shelf text embedding model, used without training; the model name is recorded |
| Query rewriting | A model turns the query into one statement in the language of the artifact and up to 8 base-library names; the query and the rewritten statement are embedded together |
| Reranking | The first 50 results are reranked by an off-the-shelf reranking model, which is given the same rewritten query that was used for retrieval |

The request for query rewriting:

```
Each item is a search query, in English, written by someone looking for a theorem in a
Lean 4 library built on Mathlib. You do not see the library. For each query give two things.
lean: one Lean 4 theorem statement in Mathlib style (statement only, no proof, no import)
for the fact the query most likely asks for. If the query is vague, guess the most likely
precise statement.
names: up to 8 Mathlib identifiers that such a statement would most likely contain. Give
full names with their namespace.
```

### Pages and packs of the fields

The page of a field (`fields/<field>.md`, made by `make_field_pages.py`) opens with the answer in one paragraph: how many of the needs of the field have a full statement, a special case, a lemma only, or no match found, counting the theorems that count as defined in Step 4. It then lists the theorems with a full statement or a special case, the links from the route of the proof with the status of each published result, what the main results of the artifact mean for the field, and every need with its answer and any note of a check or a review. `fields/README.md` is the index of the fields with the counts read both ways.

The pack of a field (`fields/packs/<field>.jsonl`, made by `make_field_packs.py`) holds one record for every pair of a need and a theorem that at least one model connected, and one record for a need with no theorem, with what a reader or an AI assistant needs to judge it: the need and its check, the answer of each model, the description and its check, the link to the source, the result of the checks against the base library, whether the proof needs only the base library, and the command that takes the theorem out. `fields/packs/README.md` defines every key and says who gives each value.

### Entry files, the facts file and the query tool

`make_agent_files.py` writes the entry files for AI agents (`llms.txt`, `AGENTS.md`), an overview of the artifact (`results/ATLAS.md`) and the facts file (`results/facts.json`). Every number in the facts file has an identifier, a unit, a definition, the file it comes from and the script that made it; a number quoted from a document is checked against that document each time the file is made. `gleaner_query.py` searches the cards and the needs of the fields by words, prints a card, the needs of a field, a fact, the named statements and the first levels of the main line, and prints the Lean statement of a theorem from the source repository; it needs the standard library of Python only. `gleaner_mcp.py` offers the same operations to an agent.

### Coverage report

One record per step, or per part of a step when the parts use different tools. The records are stored as `coverage.json` next to the catalogue. `gleaner_core.py` writes the records of step 1, together with `report.md`, a page with the counts of the core that can be published with the artifact.

| Field | Content |
|---|---|
| `step` | The step, and the part of it when there are several |
| `units_in` | The number of units the step was given |
| `processed` | The number of units for which the step wrote its fields |
| `not_processed` | Counts by reason |
| `tool` | The script and its version, the model names, or the published data that was used |
| `cost_usd`, `time` | Money spent and running time |
| `date` | When the step was run |

## Models

The scripts call language models through OpenRouter, a service with an OpenAI-compatible interface, with the key in the environment variable `OPENROUTER_API_KEY`; the identifiers below are those of OpenRouter, and the reasoning settings are set in the scripts. On the case study the calls were made between 20 November and 11 December 2026, and those of version 1.1.0 (the descriptions of the cards and the judgement of the pairs that count) on 29 December 2026.

| Step | Model | Script |
|---|---|---|
| Describe: writing the descriptions of the standalone theorems | `openai/gpt-6.2-sol` | `describe_with_conditions.py` |
| Describe: checking them | `anthropic/claude-haiku-5.5`; `anthropic/claude-opus-5.5` on random samples | `describe_with_conditions.py` |
| Describe: writing the descriptions of the concepts, the main line and the named statements | `anthropic/claude-haiku-5.5` | `describe.py`, `describe_statements.py`, `describe_main_line.py` |
| Describe: checking the descriptions of the concepts | `openai/gpt-6-luna` | `describe.py` |
| Tag: drafting the needs of a field | `google/gemini-4-hydrogen`; the draft of cryptography was written by Claude Fable 5.2 outside the script | `field_profile.py` |
| Tag: reviewing the draft | `anthropic/claude-sonnet-5.5` | `field_profile.py` |
| Tag: restating a need and judging candidates | `anthropic/claude-haiku-5.5`, `openai/gpt-6-luna` | `field_bridge.py` |
| Tag: checking the sentence of a need | `anthropic/claude-opus-5.5`, `openai/gpt-6.2-sol` | `check_needs.py` |
| Tag: judging a pair in doubt again | `anthropic/claude-opus-5.5` | `referee.py` |
| Tag: judging every full statement and special case | `anthropic/claude-opus-5.5` and `openai/gpt-6.2-sol`; `google/gemini-4-carbon` where they differ | `referee.py` |
| Tag: route of the proof, published results | `anthropic/claude-haiku-5.5`, `openai/gpt-6-luna` | `route_fields.py` |
| Tag: route of the proof, main line and definitions | `anthropic/claude-opus-5.5`, `openai/gpt-6.2-sol` | `route_fields.py` |
| Check: deeper lookup in the base library | `anthropic/claude-sonnet-5.5`, then `openai/gpt-6.2-sol` | `lookup_library.py` |
| Index: search by meaning, run on Modal | `Qwen/Qwen3-Embedding-8B`, `Qwen/Qwen3-Reranker-8B` | `search_index_on_modal.py` |
| Evaluation: proving theorems again | `anthropic/claude-haiku-5.5` in attempts 1 and 2, `anthropic/claude-sonnet-5.5` in attempts 3 and 4 | record of the run: `results/runs/reprove_measured.json` |
| Evaluation: AI agents | `anthropic/claude-haiku-5.5`, `openai/gpt-6-luna` | `agent_lookup_test.py`, `agent_reading_test.py` |
| Evaluation: judging the theorems that agents name | `anthropic/claude-opus-5.5` and `openai/gpt-6.2-sol` | `agent_lookup_test.py` |
| Evaluation: does a theorem fit the problem of a reader | `openai/gpt-6.2-sol` writes the statements, `anthropic/claude-opus-5.5` judges them; `openai/gpt-6.2-sol` and `anthropic/claude-haiku-5.5` prove | `usefulness_test.py`, `usefulness_repeats.py`, `usefulness_lean.py` |
| Evaluation: bridge check of the full statements | `openai/gpt-6.2-sol` writes, `anthropic/claude-opus-5.5` judges | `bridge_full_statements.py` |

## Evaluation

### Search

- A test query is written for a target entry by a model that sees the statement with the name hidden. A short query of 6 to 15 words and a full sentence are written for each target.
- Entries whose statement text is identical once the name is removed count as the same answer.
- Reported: the share of queries whose target is ranked first, within the first 10, and within the first 50.
- The catalogue size, the number of queries, and which models wrote queries, descriptions and rewritten queries are reported with the numbers.

### Descriptions

- Reported per kind of unit: the share of descriptions that the check finds faithful, and the share it finds readable without the artifact (for a group: informative).
- The writing model, the checking model and the number of descriptions checked are reported with the numbers.

### AI agents

The lookup test (`agent_lookup_test.py`, `results/agent_lookup_test/`) asks an agent for a theorem that states a given fact. The facts are theorems drawn at random from the cards, each described in one or two sentences by a model that saw the statement with its name hidden; none of them is a need of a field, so no page of the catalogue answers a question directly. Each model answers each question under two conditions, with at most 20 turns: with the entry file of the catalogue and the query tool, and with the source of the artifact and tools that search it with regular expressions and read lines. An answer is right when it names the theorem that was drawn, or another theorem that two stronger models of different vendors judge to state the fact; these judges read the statement with its conditions and do not see the condition of the test. Reported per model and condition: right answers with a 95% interval, answers "not found", wrong answers, tool calls and cost per question.

The reading test (`agent_reading_test.py`, `results/agent_test/`) has questions about numbers of the paper or the catalogue and a few lookup questions, and adds the condition with the paper alone.

### Does a theorem fit the problem of a reader

The theorems of an artifact are written for its own proof, and their wording often differs from the wording of a field, so a theorem that was found still has to be connected to the problem at hand. The test (`usefulness_test.py`, `results/usefulness_test/`) measures whether that works. A model plays the reader. The fact is first written in Lean in the wording of the field, by a model that does not see the catalogue; the statement counts when it compiles and a second model judges it faithful to the sentence. The model then proves it twice, with the same request and at most 6 attempts: with the base library alone, and with the theorems that the catalogue lists for the fact as well. The difference is what the theorem adds. Facts with a full statement and facts with a special case only are reported apart: facts proved under each condition, facts proved under one condition only, with an exact McNemar test, attempts and cost.

A model that proves a fact once may fail the next time, so the share of runs that succeed is measured with repeats (`usefulness_repeats.py`). One model proves each fact with a full statement five times under each condition. For each fact the difference of the two shares is taken, and the result is the mean of these differences over the facts, with a bootstrap interval over the facts and a two-sided sign-flip test.

### Proving a theorem again

A model receives the Lean statement of a theorem, Lean compiles the proof it writes, the errors go back to the model, and at most 4 attempts are made. Theorems are drawn at random from a class (standalone theorems whose proof needs only the base library; standalone theorems whose proof uses content of the artifact). Reported per class: the share proved, the mean and median cost per theorem with a 95% interval, and the cost per theorem proved (`results/runs/reprove_measured.json`). The cost of larger classes is extrapolated from the number of lines to be rewritten and stated as an extrapolation (`results/riemann-hypothesis-first-release/reprove_classes.json`).

### Bridge check of the full statements

For each need answered by a full statement, a model writes the need as a Lean statement and a proof of it that may use the theorem of the card, which the script passes as a hypothesis built from the statement of the card, so that the model cannot change it (`bridge_full_statements.py`). Lean compiles each attempt against the base library alone. Reported: the needs for which a bridge compiles, whether it uses the theorem of the card, and the judgement of a second model on whether the Lean statement is faithful to the sentence of the need (`results/runs/bridge_full_statements.json`).

### Asking a model for the uses of a theorem

As a comparison with the answers for the needs, models can be asked directly, from the description and the object tags of a theorem, which fields use it (`tag_fields.py`). Reported: the number of theorems for which both models name a use.

## What a catalogue reports

| Claim | Quantity |
|---|---|
| The standalone check can be run without building the artifact | Number of statements checked, standalone count, cost; agreement with the dependency graph where both exist |
| Reuse cost is known for every declaration | Distribution of `statement_carry` and `proof_carry` |
| Declarations that are not standalone are reusable as groups | Number of groups and the entries they cover |
| The catalogue contains results the base library does not have | Distribution of `overlap` over the standalone statements |
| Descriptions can be relied on | Share of descriptions that an independent check finds faithful and readable without the artifact, per kind of unit |
| People of an applied field can find what serves them | For each field profile: the needs by their answer; the links from the route of the proof |
| Entries can be found without special equipment | Word search over the card file and the link check |
| Entries can be found | Search results as defined above, with and without the description, query rewriting and reranking |
| The process is cheap | Cost of every step from the coverage report |
| A theorem can be taken out | Share of a fresh sample of theorems that compile after being taken out, and of whole files |
| The base library is searched beyond one step | Cards certified and pointers of the deeper lookup |
