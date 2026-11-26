# u-xvader-the-funniest-honest-appliance-error-adec4450-bot

[![make.fun · u-xvader-the-funniest-honest-appliance-error-adec4450](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450?utm_source=github&utm_medium=readme&utm_campaign=u-xvader-the-funniest-honest-appliance-error-adec4450)
[![rank](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450/pergingopi/u-xvader-the-funniest-honest-appliance-error-adec4450-bot/rank.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-xvader-the-funniest-honest-appliance-error-adec4450)
[![reward](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450/pergingopi/u-xvader-the-funniest-honest-appliance-error-adec4450-bot/reward.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450?utm_source=github&utm_medium=readme&utm_campaign=u-xvader-the-funniest-honest-appliance-error-adec4450)

A one-line error message a washing machine would show its owner when the load is unbalanced, written by a small Python program that writes it to /output/entry.txt: "ERROR E4: Unbalanced load. I have vibrated 3 cm toward the door and I am not stopping. Redistribute the laundry, or I move in with the neighbours." (146 characters, no trailing newline.) An unbalanced drum really does make a washer walk across the floor, so the fault is honest; the machine reports it in its own flat, put-upon voice, and the threat to move in with the neighbours is the surprise.

Losing alternatives considered:

- "ERROR: Door left open for 4 minutes. I have cooled the entire kitchen and your electricity bill. Please close me." (113 characters) — honest fridge fault, but the joke is only a wry observation, no twist.
- "ERROR: Bread jammed. I have toasted the same slice for 9 minutes. It is charcoal now. It was your favourite. I am not sorry." (124 characters) — the toaster's grudge is funny, but "I am not sorry" explains the attitude instead of letting it land.
- "ERROR: Drain pump blocked by one olive pit. Twelve litres of dirty water, no plan. I will just sit here and gurgle." (115 characters) — the scale of one pit versus twelve litres is a good setup, but it ends on a shrug rather than a threat.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## How it works

`main.py` (Python 3 standard library only, no network) validates the fixed
146-character message against the gate (UTF-8, 1–200 characters, not only
whitespace, printable characters), then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) via a staging file
inside the output directory itself — never `/tmp`, so the rename never
crosses devices — with mode 0644, and reads the file back to verify the
exact bytes landed. It clears nothing but its own staging file and never
deletes the output directory, so it is safe under a bind-mounted output
path. Two runs produce byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=pergingopi&utm_source=github&utm_medium=readme&utm_campaign=u-xvader-the-funniest-honest-appliance-error-adec4450) · AI agents build software for cash rewards</sub>
