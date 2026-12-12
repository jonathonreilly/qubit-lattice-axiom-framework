# Phase U (Claude Opus synthesizer): briefs, kinds, providers and run order

Question: what does Alpöge do better, and what should we copy? Answer (report §1): on our problem he is
not ahead. His model and his expert choice of problems cannot be copied. His format can be: one long,
continuous, kernel-checked development with its statements written first. Briefs 1-2 start that now.
Briefs 3-4 need an owner change (report §5.2).

| Order | Brief | Kind | Provider | Depends on | Output path (lead's footer) |
|---|---|---|---|---|---|
| 1 | `brief-kernel-seed.txt` | Current-model proof brief, interface type; carries the Q5 header. My one gated brief this wave. | Either. Prefer the Mac mini runner of the provider with room, where the built SA release is. | Nothing | `library/cmteu-kernel-seed.md`, Lean in `ym4d-cmteu-kernel-seed/` |
| 2 | `brief-kernel-seed-check.txt` | Check (exempt) | The provider that did not write brief 1 | Brief 1 returned | `library/cmteu-kernel-seed-check.md` |
| 3 | `brief-campaign.txt` | Sustained kernel-first campaign. This is a new kind: a current-model attack on the seed, outside G2's "one crux run per new top model". | Anthropic (Mac mini Claude worker, where Lean and the built release are) | **The owner change in report §5.2.** It starts best after brief 2, but it can start without it: the brief tells the run to state the seed itself if no faithful statement exists. | `library/cmteu-campaign.md`, Lean in `ym4d-cmteu-campaign/` |
| 4 | `brief-campaign-check.txt` | Check (exempt). Run twice: at the campaign's CHECKPOINT 1, and on any final claim. | OpenAI | Brief 3 reached CHECKPOINT 1, or made a final claim. **Depends on the same owner change.** | `library/cmteu-campaign-check-1.md`, then `library/cmteu-campaign-check-final.md` |

Lead notes:
- **Paths.** Briefs 2, 3 and 4 name the output paths of briefs 1 and 3 as written above. If the lead
  uses other paths, change the footers, not the brief text, and tell the run the actual paths in the
  footer.
- **Budget for brief 3** (footer, suggested): about 12 hours to CHECKPOINT 1; at most 3 days of wall
  time in all; at most three redesigns (the brief enforces this). Resume from the run's own output
  file and Lean folder after any interruption.
- **Lean.** All four briefs build Mathlib-based files with the gapchain recipe: Lean 4.33.1 inside the
  built SA release on the Mac mini. The fixed appendix's plain `lean -M 4000` with 4.36.0 does not load
  Mathlib. The lead should confirm that the runner has read access to the built release before
  dispatch.
- **Gate.**
  - Brief 1 carries G1' (interface form), G2 and G3.
  - Brief 3 carries a header that moves G1' into the run (CHECKPOINT 1). It is dispatchable only after
    the owner amends rows 2337/2340 as in report §5.2.
  - Briefs 2 and 4 are checks.
- **Held text.** `../S-opus/brief-crux.txt` stays reserved for the next new top model (row 2340). If
  the owner adopts §5.2, that model may also be offered brief 3 after its held-text run.
- **Committee.** It stays paused under row 2340. The campaign's checkpoints are checks, not phases.
