# A tiny example

An artifact of eight declarations, small enough to follow by hand: a proof of the Pythagorean theorem. In a right
triangle ABC with the right angle at C, the proof drops the altitude from C onto the hypotenuse AB, which cuts the
triangle into two small triangles, and uses that each small triangle is similar to the large one. The artifact builds
on a base library that has points, segments, angles, perpendicular lines, triangles and similarity. It defines two
concepts of its own and proves six theorems.

## What the artifact has

Each declaration has a name, a formal statement, a proof, and the checker's verdict that it holds. It has no
explanation; the last column below is ours.

| Declaration | Kind | What it says |
|---|---|---|
| `Foot` | definition | The foot of the altitude: the point where the perpendicular from C meets the hypotenuse. |
| `Parts` | definition | The two small triangles that the altitude cuts the triangle into. The definition uses `Foot`. |
| `angle_sum` | theorem | The angles of a triangle add up to 180 degrees. Statement and proof use the base library alone, and the base library already has this theorem. |
| `Parts.right` | theorem | Each small triangle has a right angle. |
| `Parts.similar` | theorem | Each small triangle is similar to the large one. The proof cites `Parts.right` and `angle_sum`. |
| `altitude_sq` | theorem | The square of the altitude on the hypotenuse equals the product of the two segments into which it cuts the hypotenuse. The statement uses the base library alone; the proof cites `Parts.similar`. The main theorem does not use it. |
| `leg_sq` | theorem | The square of a leg equals the hypotenuse times the segment from that leg's endpoint to the foot of the altitude. The statement mentions `Foot`; the proof cites `Parts.similar`. |
| `pythagoras` | theorem | The main theorem: the squares of the two legs add up to the square of the hypotenuse. The statement uses the base library alone; the proof cites `leg_sq`. |

The file of the lemmas opens with "assume that the angle at C is a right angle", and the theorems after it do not
repeat this hypothesis.

`declarations.csv` has one row per declaration. `edges.csv` has one row per dependency: `type` when the statement of the
first declaration mentions the second, `body` when its value or its proof does.

## What Gleaner adds

Run the core on it:

    python scripts/gleaner_core.py examples/tiny/version.json examples/tiny/declarations.csv examples/tiny/edges.csv out

What comes out, and how to read it:

- `angle_sum`, `altitude_sq` and `pythagoras` are standalone: their statement set is empty, so the base library is
  enough to state them.
- The proof set of `angle_sum` is empty. The proof set of `pythagoras` has six members: `leg_sq`, `Foot`, `Parts`,
  `Parts.similar`, `Parts.right` and `angle_sum`. Its statement can be read by anyone; its proof needs most of the
  artifact. This is why the statement and the proof are counted apart.
- `Parts` and `leg_sq` need `Foot` and nothing else, so they form one group: bring `Foot` along and both can be used.
  `Parts.right` and `Parts.similar` need `Foot` and `Parts`.
- `Foot` is the most needed concept: the statements of four declarations need it.
- The main line runs from `pythagoras` to `leg_sq` to `Parts.similar`. `altitude_sq` is a by-product: the main theorem
  does not use it, so a reader who follows the main line never sees it.

The later steps add the rest of what a reader needs. For `altitude_sq`:

| Question about this result | What the artifact has | What Gleaner adds | Step |
|---|---|---|---|
| What is it | The name `altitude_sq`, a formal statement and a proof | A description in plain language | Describe |
| Is it correct | Verified by the checker | Nothing; it is not verified again | |
| Where is it | Somewhere in a file, with no index | `Tiny.Lemmas`, lines 19 to 25, with a link | List |
| What must come along to use it alone | Not written | To state it: nothing from the artifact. With its proof: five declarations | List |
| Is a hypothesis written elsewhere | "The angle at C is a right angle", at the top of the file | Recorded on the theorem | Check |
| Does the base library already have it | Not written | Not found by the checks, with a link to a search of the base library | Check |
| Which fields rely on it | Not written | Surveying: the need "find the height from the two segments of the base" is answered in full | Tag |
| How to find it | By reading everything | A card, search by words and by meaning, an entry point for AI assistants | Index |

A surveyor who needs the height of a right triangle from the two segments of its base searches the catalogue in her
own words, gets the card of `altitude_sq`, and learns what the theorem says, that it can be stated with the base
library alone, that it needs the right angle at C, and where it is. She does not read the proof of the Pythagorean
theorem.

This example is a table of names and dependencies, not Lean source.
