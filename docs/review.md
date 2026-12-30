# Reviewing a catalogue

A catalogue made by Gleaner is a screening. This page says what a human reviewer is asked to judge, in which format, and where the result is published.

## What can be reviewed

| Review | Sample | The reviewer judges | Needs |
|---|---|---|---|
| Descriptions | 100 cards drawn at random | Is the description faithful to the Lean statement? Can it be read without the proof? | Lean, or a mathematician who reads Lean statements |
| Use tags | 50 cards with a use tag | Is the theorem relevant to the field in the way the tag says? | someone of the field |
| Needs of a field | every need of the field's profile (about 30) | Is the sentence correct as written? If not, what is the precise statement? Is an important fact missing? | someone of the field |
| Answers for the needs | every theorem listed as a full statement or a special case for the field | Is the relation right, read against the Lean statement? | someone of the field who reads Lean statements, or together with one who does |
| Route of the proof | the links of the field's page to published results, main-line theorems and definitions | Does the field use this result in the way the link says? Does the formal statement match the published result? | someone of the field who knows the literature |

## File formats

All files are CSV in UTF-8 with a header row. The reviewer fills the columns marked "reviewer".

**Descriptions** (`descriptions_sample.csv`): `no`, `card_id`, `name`, `link`, `hypotheses_written_elsewhere`, `description`, then for the reviewer `faithful (yes/no)`, `readable_without_the_proof (yes/no)`, `note`. The link leads to the Lean statement. For the first release and the consolidated branch of the Riemann Hypothesis proof the statement is not copied into the file, because those versions carry no licence.

**Use tags** (`tags_sample.csv`): `no`, `card_id`, `name`, `link`, `description`, `field`, `use_tag`, then for the reviewer `relevant (yes/no/unsure)`, `note`.

**Needs of a field** (`<field>_needs_review.csv`): `need`, `area`, `sentence`, `check_by_two_models`, `precise_statement_proposed_by_a_model`, `answer_for_the_need`, then for the reviewer `correct_as_written (yes/no)`, `precise_statement`, `missing_fact`, `note`.

**Answers** (`<field>_answers_review.csv`): `need`, `theorem`, `link`, `relation`, `relation_judged_by`, `reason`, then for the reviewer `relation_is_right (yes/no)`, `relation_should_be`, `note`.

**Route of the proof** (`<field>_route_review.csv`): `statement`, `title`, `kind`, `status_in_the_proof`, `use`, `how`, `link`, then for the reviewer `the_field_uses_it (yes/no/unsure)`, `formal_statement_matches (yes/no/not checked)`, `note`.

A sample is drawn from the public files with a seed that is recorded with the sample, so that a second reviewer can be given the same sample.

## Where a review goes

A finding becomes one row of `results/<catalogue>/fields/reviews.csv`: `field`, `kind`, `unit`, `finding`, `reviewer`, `date`, `status`. `scripts/make_field_pages.py` prints the finding on the page of the field next to the item. A reviewer is named only after agreeing to it. A finding that changes an answer also becomes a row of `reviewed_answers.csv`, which overrides the answers of the models, and the earlier answer is kept.

## What the reviews of the case study found

The case study has reviews for control theory, cryptography, optimization, and imaging and tomography; the last two came from researchers who used the pages after the release. The first two found the same three kinds of problem: a sentence in plain language that is false as written although a nearby true statement exists; an answer that matched words and not mathematics; and a result that the proof states or derives from a more general hypothesis without proving it outright. The catalogue answers each of them: two stronger models check every sentence, stronger models judge every full statement and special case against the Lean statement, and every link to a published result gives its status in the proof.
