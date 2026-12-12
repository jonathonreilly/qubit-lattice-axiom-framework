# Phase H (Claude Opus synthesizer): briefs, providers and run order

Each brief goes verbatim to a model that has read neither plan, followed only by
`../process-appendix.txt` and an output footer.

| Order | Brief | Provider | Kind | Why this provider |
|---|---|---|---|---|
| 1 | brief-neutral-exit.txt | OpenAI | proof or counterexample | The exit result it starts from (row 2241) is a Claude note, so another provider should attack the next step. |
| 2 | brief-window-step.txt | OpenAI | proof or refutation (repair round) | This is the rule 13 (g) repair round for row 2235 (Fable), so it goes to the other provider. |
| 3 | brief-check-mixture.txt | OpenAI | check of row 2241 (Opus) | Rule 12: Codex checks Claude notes. |
| 4 | brief-check-wallcharge.txt | OpenAI | check of row 2235 (Fable) | Rule 12: Codex checks Claude notes. |
| 5 | brief-window-tool.txt | Anthropic | one-loop verdict on form L | Every form-L row so far (2045, 2066, 2069, 2073) is by Codex astra, so a Claude author gives a different derivation. |
| 6 | brief-flux-bridge.txt | Anthropic | proof or counterexample | Its inputs come from Claude notes (2235, 2239, 2241) and Codex's Kanazawa reading (2230). Either provider works; this one balances the load. |
| 7 | brief-lit-neutral.txt | OpenAI (luna reading model) | reading | Reading goes on the cheap reading model. |
| 8 | brief-open-crux.txt | either: newest, strongest model available | open attack | Neither provider has a mechanism on file, so no provider is preferred. |

Short-slot order (if only some slots are free, start them in this order): 3, 4, 1, 2, 5, 7, 6, 8.
Checks go first because results 2241 and 2235 steer briefs 1, 2 and 6. Rule 12 (g) says an
obstruction steers only after a cross-provider check.

Decision rules (the report gives more detail):
- If check-mixture finds that Theorem K FAILS, stop neutral-exit and re-brief it as a stiffness-only
  exit.
- If check-wallcharge finds that Theorem 2 FAILS, stop window-step and flux-bridge and re-brief them
  without the charge formula.
- If neutral-exit gives a model in the class of P, or finds the missing step equivalent to the neutral
  gap, move the stiffness share to window-tool and open-crux.
- If window-tool proves a surviving harmonic term (K-a), end form L as a finite-certificate route.
- If lit-neutral finds a source that settles Q1 or Q3, end the matching probe early.
