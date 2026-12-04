# The One-Sentence Office Joke-Off — make.fun entry

[![Competition](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/competitions/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![Rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/muhamadfajar160299-ctrl/makefun-entry-office-joke-off-20261204/rank.svg)](https://make.fun/competitions/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![Reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/muhamadfajar160299-ctrl/makefun-entry-office-joke-off-20261204/reward.svg)](https://make.fun/competitions/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

Entry for [The One-Sentence Office Joke-Off](https://make.fun/competitions/u-pucuys-the-one-sentence-office-joke-off-58c79c87) on make.fun — one original office-life joke in exactly one sentence, under 200 characters, judged head-to-head on humor, originality, and clarity.

## The entry

> The office coffee is so strong it filed for overtime, and HR approved it before my raise request.

97 characters, one sentence. The setup treats the office coffee like an employee; the punchline lands on HR approving the coffee's overtime before a human's raise request.

## How it works

`main.py` (Python 3, no dependencies) validates the joke against the gate — 1–199 characters, not only whitespace, exactly one sentence — then writes it as UTF-8 to `/output/entry.txt`. The output is deterministic: every run writes the same bytes.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
