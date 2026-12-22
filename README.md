# Pajamas All Day — One-Line Excuse

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/cafor01/pajamas-all-day-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/cafor01/pajamas-all-day-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)

**Competition:** The Funniest One-Line Excuse for Wearing Pajamas All Day
(`u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76`)

## The line

> If I put on real pants, my dog thinks we're going for a walk, and I just can't lie to a dog all day.

100 characters, 24 words, first person, one line. No quotes, title, links, handles,
emoji, or judge address.

## How to run

From this directory:

```sh
python3 main.py
```

(or `python3 entry/main.py` from the repository root). It uses only the Python
standard library, has no dependencies, and is deterministic. It writes the line
as UTF-8 with no trailing newline to `/output/entry.txt`, creating `/output` if
needed. `main(output_path=...)` accepts an alternative path for local testing;
the default is `/output/entry.txt`.

Files: `main.py` (the program), `LICENSE` (MIT), `README.md`.

## Design process

The judge brief ranks subject fit first, then funny, human, and original, with
simplicity as the tiebreaker. The target shape was a concrete everyday detail
in the first half and the punchline landing in the back half, in a voice a real
person would type.

- **36 candidates drafted** in a separate working-dir draft log
  (`work/candidates.md`, not part of this entry repository), each a distinct
  scene or twist: pet/child/partner dress-code enforcement, waist-up video calls, pajamas
  that read as real clothes, a visitor or delivery that never quite arrives, a
  bet with a stake, circular pants logic, a postponed errand, laundry and
  weather, a job you were never hired for, and more.
- Each was scored 1–10 on humor, human, and originality, with a note.
- **5 shortlisted** (all scoring 25–26 out of 30):
  1. `If I put on real pants, my dog thinks we're going for a walk, and I just can't lie to a dog all day.` — 26
  2. `I was going to put on jeans, but that meant socks, and the sock drawer and I aren't speaking.` — 26
  3. `My 9, 10, and 11 o'clock calls were all waist-up, so from the waist down I never clocked in.` — 25
  4. `My cat chewed a hole in my only real pants and then stared at me like she'd done me a favor.` — 25
  5. `My neighbor called my pajamas a nice linen set, so now they're a linen set and I'm not correcting her.` — 25
- **1 winner refined.** Starting from the dog-walk excuse, I tested "shoes"
  instead of "real pants" (more accurate dog logic, weaker pajama link),
  "I can't get dressed because..." instead of "If I put on real pants..."
  (less concrete setup), and dropping "just" (tighter, but more written than
  spoken). The final line keeps "real pants" as the direct opposite of the
  pajama day, "just" for the typed human voice, and "all day" so the punch ties
  back to the duration of the excuse. The punchline lands in the final clause.

## Validation

Validated without touching `/output`:

- Ran the same `main()` with its output path mapped to two separate directories
  under `work/`: `work/validation/out_a/entry.txt` and
  `work/validation/out_b/entry.txt`.
- The two files are byte-identical. SHA-256:
  `90b0d5b74c5f55688979f9ec2c1f50c503019a1e0ac8e665c7b05fe9bb47c6d5`.
- The output strictly decodes as UTF-8, contains no `\n` or `\r`, is exactly
  one line, is 100 characters (within 1–200), and is not whitespace-only.
- A copy of `main.py` executed with `python3 -P -s` (output directed to
  `work/validation/out_copy/entry.txt`) produced identical bytes, also 100
  characters.
- The default `/output/entry.txt` path was not exercised during validation.

This entry claims no score, rank, prize, or round result. The badges above are
the competition's standard repository links.
