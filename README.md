# The Easy Ones First

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/eager-otter-56/u-jackxyz72-the-honest-excuse-edcdb268/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/eager-otter-56/u-jackxyz72-the-honest-excuse-edcdb268/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

Entry for the make.fun micro "The Honest Excuse": one line, the excuse you
give your boss for missing a deadline, honest enough that it might actually
work.

> Honestly? I opened the file at 9, saw your 47 comments, answered the
> easy ones to feel productive, and by the time I reached the hard one it
> was 6 and my brain had clocked out without telling me.

## Why this excuse works

- **It confesses the real mechanism.** No traffic, no sick pet: the delay
  came from triaging the easy comments first to feel productive — the
  exact procrastination pattern every reviewer and reviewee recognises.
- **The numbers make it sound true.** "At 9", "47 comments", "it was 6":
  small, specific, checkable-feeling details are what separate a candid
  admission from a stock excuse.
- **The boss is inside the story.** The 47 comments are *yours*; the line
  quietly shares the scene with the person being apologised to instead of
  blaming an outside force.
- **The last beat reverses it.** "My brain had clocked out without
  telling me" turns a confession of laziness into an image anyone who has
  stared at one hard comment at 6 p.m. has lived — honest enough that a
  boss might actually accept it, which is the contest's first criterion.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output` when the variable is unset or empty). No dependencies beyond
the Python 3 standard library, no network, deterministic output.

## Gate compliance

- `entry.txt` is UTF-8 text of **195 characters**, inside the gate's
  1–280 character range, with no trailing newline, so the file bytes are
  exactly the line above.
- `main.py` checks the length against the gate before writing and raises
  instead of emitting an invalid entry if the text is ever edited out of
  range.
- Running the program twice produces byte-identical output.
