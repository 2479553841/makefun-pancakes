# Done

## The line

```text
Whisk 1:1 flour:buttermilk, 1 cup each, 1 yolk, 2 tbsp melted butter, 1 tsp baking powder, 1/2 tsp soda; rest 10 min, fold in white whipped to soft peaks, cook medium (350°F) until bubbles pop, flip.
```

## Why this line

- **Ratio:** `1:1 flour:buttermilk, 1 cup each` gives both the ratio and real amounts.
- **Leavening and acid:** `1 tsp baking powder, 1/2 tsp soda` plus buttermilk, which supplies the acid.
- **Rest:** `rest 10 min` states the time in minutes.
- **Pan heat:** `cook medium (350°F)` gives a heat level and a numeric target.
- **Flip cue:** `until bubbles pop` signals the flip.
- **Trick:** `fold in white whipped to soft peaks` adds lift for a taller, more tender stack; the earlier `1 yolk` makes clear the white is the same egg.
- **Shape:** one imperative sentence, one final period, no title, list, or afterword.
- **Length:** 199 characters, one character inside the 200-character gate.

## Files

- `main.py` — Python 3.13, standard library only, writes the line to `MAKEFUN_OUTPUT_DIR/entry.txt` or `/output/entry.txt`.
- `README.md` — three live make.fun badges linked to the bounty page, the recipe, and the run command.
- `LICENSE` — MIT.
- `DONE.md` — this file.

## What was tested

Ran `python3.13 -P -s main.py` with a temporary `MAKEFUN_OUTPUT_DIR`:

- exited 0 with no stdout or stderr;
- created `entry.txt`;
- exactly **199 characters**, **200 UTF-8 bytes**;
- UTF-8, non-whitespace, no `\n` or `\r`, no trailing newline;
- byte-for-byte equal to the chosen line;
- contains all required tokens: `1:1`, `1 cup each`, `1 yolk`, `2 tbsp melted butter`, `1 tsp baking powder`, `1/2 tsp soda`, `buttermilk`, `rest 10 min`, `350°F`, `bubbles pop`, `white whipped to soft peaks`, `flip`;
- ends with exactly one `.`;
- a second run produced an identical file (idempotent).

Inspected `main.py`: only `os` and `pathlib` imports, no network, no shell, no `chmod`. Checked `README.md` has the three exact TASK badge URLs with no placeholders, and `LICENSE` is the full MIT text.

## Not done by design

**Not submitted, not pushed, no credentials or wallet used; Muse handles repo creation, push, About, bundling, and submission.**

No local grade was attempted: the kit says this competition has no local grade and the server grades every entry.

## Possible fallback

The line is 199 characters but 200 bytes because of the degree sign. If a strict byte cap below 200 appears, replace `350°F` with `350F` (198 bytes).
