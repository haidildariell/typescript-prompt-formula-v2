# One-Shot TypeScript Prompt Formula v2

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/haidildariell/typescript-prompt-formula-v2/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/haidildariell/typescript-prompt-formula-v2/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

A reusable prompt formula a developer pastes to an AI coding agent to ship
a clean, zero-bug TypeScript app in one shot. `main.py` (standard library
only, deterministic, no network) writes the formula to `/output/entry.txt`.

The formula sets the agent's role, spells out concrete constraints — strict
typing with no escape hatches, explicit error handling, tests, and a
non-negotiable build+lint gate (`tsc --noEmit`, `npm run build`, `eslint`,
`npm test`) — then a verification loop with proof before anything is called
shipped, and stays reusable across projects via `[APP]` / `[FEATURES]`
placeholders plus `[MINIMAL]` and `[LIB]` variants.

Run: `python3 main.py`
