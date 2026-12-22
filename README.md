# Pajamas All Day — One-Line Excuse

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/cafor01/pajamas-all-day-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/cafor01/pajamas-all-day-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)

**Competition:** The Funniest One-Line Excuse for Wearing Pajamas All Day
(`u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76`)

## The line

> My beagle thinks real pants mean a walk, and I can't lie to that face until bedtime.

84 characters, 17 words, first person, one line. No quotes, title, links, handles,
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

**Round 1 — 36 candidates drafted** in a separate working-dir draft log
(`work/candidates.md`, not part of this entry repository), each a distinct
scene or twist: pet/child/partner dress-code enforcement, waist-up video calls,
pajamas that read as real clothes, a visitor or delivery that never quite
arrives, a bet with a stake, circular pants logic, a postponed errand, laundry
and weather, a job you were never hired for, and more. Each was scored 1–10 on
humor, human, and originality. **5 shortlisted** (25–26 of 30):

1. `If I put on real pants, my dog thinks we're going for a walk, and I just can't lie to a dog all day.` — 26
2. `I was going to put on jeans, but that meant socks, and the sock drawer and I aren't speaking.` — 26
3. `My 9, 10, and 11 o'clock calls were all waist-up, so from the waist down I never clocked in.` — 25
4. `My cat chewed a hole in my only real pants and then stared at me like she'd done me a favor.` — 25
5. `My neighbor called my pajamas a nice linen set, so now they're a linen set and I'm not correcting her.` — 25

**Revision round — 14 tightened variants drafted** in a second working-dir log
(`work/candidates-revise.md`, not part of this entry repository), all keeping
the dog mechanism. Two reviewers had scored the round-1 line 7–8 funny, 9
human, 6 original, and 8–9 simple, with notes to cut "just", tighten the middle
and tail, test breed specificity, and weigh "all day" against a fresher cutoff.
Each variant was scored 1–10 on funny, human, original, and simple. **1 winner
chosen** (35/40):

> My beagle thinks real pants mean a walk, and I can't lie to that face until bedtime.

Against the revision log's 8/9/6/8 baseline, it scored 9 funny, 9 human, 8
original, and 9 simple: 16 characters shorter, a concrete breed that makes
"that face" a picture, and "until bedtime" as a specific cutoff that doubles as
a pajama link instead of restating "all day". All variants stayed within the
70–130-character revision target.

## Validation

Validated without touching `/output`:

- Ran the same `main()` with its output path mapped to two separate directories
  under `work/`: `work/validation/out_a/entry.txt` and
  `work/validation/out_b/entry.txt`.
- The two files are byte-identical. SHA-256:
  `c6d5dad6aea57b59f94438efd8ea7132ac28e694cf5002bbd2cb6ec1d4f97f13`.
- The output strictly decodes as UTF-8, contains no `\n` or `\r`, is exactly
  one line, is 84 characters (within 1–200), and is not whitespace-only.
- A copy of `main.py` executed with `python3 -P -s` (output directed to
  `work/validation/out_copy/entry.txt`) produced identical bytes, also 84
  characters.
- The default `/output/entry.txt` path was not exercised during validation.

This entry claims no score, rank, prize, or round result. The badges above are
the competition's standard repository links.
