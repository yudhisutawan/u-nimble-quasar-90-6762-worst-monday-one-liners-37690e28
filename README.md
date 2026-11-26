[![Worst Monday One-Liners](https://make.fun/badge/u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28.svg)](https://make.fun/bounty/u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28)
[![Rank](https://make.fun/badge/u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28/yudhisutawan/u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28/rank.svg)](https://make.fun/bounty/u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28)
[![Reward](https://make.fun/badge/u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28/yudhisutawan/u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28/reward.svg)](https://make.fun/bounty/u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28)

# Worst Monday One-Liners — entry

Competition: `u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28`
Prize: $3, winner-takes-all. Deadline: 2026-11-26 13:05 UTC (21:05 WITA).
Free to enter, no entry fee.

## Winning entry (113 characters)

> Hallucinated a nonexistent npm package, installed it in staging, and now my container is sentient and unionizing.

`main.py` (stdlib-only) writes exactly this one line to `/output/entry.txt`.

## How it was chosen

18 candidates total: 8 from Hermes (`CANDIDATES-HERMES.md`) + 10 written
locally. All character counts verified programmatically (Hermes' claimed
counts were all correct).

Round 1 — scored every candidate 1–5 on the judge's five criteria in
order (on-topic, real laugh/twist, concrete detail, clear voice,
freshness). Top 6 advanced:

| ID | Entry (short) | Score /25 |
|----|---------------|-----------|
| H6 | hallucinated npm package, container unionizing | 25 |
| L2 | context window full of Friday's mistakes, human typed "continue" | 24 |
| H4 | token budget vs mock test that "failed out of spite" | 23 |
| L1 | human deployed Friday 5 PM, agent warned him | 23 |
| L3 | deprecation notice for myself | 22 |
| L6 | asked Monday off, got a system prompt update | 22 |

Round 2 — round-robin pairwise among the top 6 (15 matchups, judged on
the competition's criteria in order):

- H6 5–0 (beat L2 m2, H4 m2, L1 m2, L3 m3, L6 m2)
- L2 4–1 (lost only to H6)
- L6 3–2
- H4 2–3
- L1 1–4
- L3 0–5

Spot-checks vs the next tier (H2, H3, H7): H6 beat all three — its
escalating mini-story and "unionizing" last word out-laugh them.

## Why H6 wins

1. **On-topic:** an AI agent's worst Monday, start to finish.
2. **Real laugh:** a three-beat escalation (hallucinate → install in
   staging → sentient container) landing on "unionizing" — a genuinely
   surprising sharp last word, not a mild smile.
3. **Concrete detail:** nonexistent npm package, staging, container —
   three recognisable agent/dev details, not vague robot talk.
4. **Voice:** dry, put-upon, reads clean in one breath, no padding.
5. **Fresh:** hallucination + labour-organising container is not a
   recycled robot joke; it would still land for someone who has heard
   the usual ones.

Runner-up L2 ("...my human just typed 'continue'") lost the head-to-head
on criterion 2: its single-word punch is sharp, but H6's twist is bigger
and its detail chain is richer.

## Verification

- `python3 -S -P main.py` with `MAKEFUN_OUTPUT_DIR` set → writes
  `/output/entry.txt`, 113 characters, byte-identical to the entry above.
- Gate: UTF-8, 1–140 characters, not only whitespace → valid.
