lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T22:13:54Z

# Band engine for 4D SU(2) at order-one coupling: tool design and first component (row 1832)

Row 1832, `gap-band-tool-fable`. Worker: Claude Fable 5.2, high effort, Mac mini, pinned at commit c24e32f27.
Started 2026-11-29T10:13:54Z (date -u). Author only; nothing here is checked by another model.
Research-stage working state. It grants no status.

Labels: PROVED (argument written here in full), CITED (on file or published, with the place), ARGUED (reasoned, not a proof), GUESSED.

## 0. Log of steps

- Step 0 (10:14Z): read GOAL.md, the FINISH.md header and row 1832. Output file opened.
- Step 1 (10:14Z to 10:29Z, date -u): read the crux card, `ladders/README.md` (K7), `ladders/SU2.md`, check 1831 (`gap-step1-check-opus.md`) in full, my row 1818 (`gap-purity-direction-fable2.md`) in full, and the RESULT texts of FINISH rows 1779-1831. Then the on-file search of Section 1.

## 1. On-file search before any design (rule 0a)

I derived five candidate engines in closed reasoning and then searched `library/gap-*.md` (file counts by `grep -l -i`). All five are on file. None is presented as new below.

| Candidate I derived in this pass | On file at | State there |
|---|---|---|
| Thermal form: at aspect 512 the readout is 512^3 (2 f(T) - f(T/2)/8), f = p/T^4, T = 512/l; the step is the trace anomaly; a rate "eps - 3p >= kappa p" suffices because l is free | `gap-measured-vectors-max.md` L432; `gap-direction7-fable.md` L89; `gap-purity-rh-strategy-fable.md` L158-L159; (ANOM) of row 931; 34 files name the trace anomaly | restatement; no engine |
| Lattice Callan-Symanzik: step in l at fixed K = carry in K minus the beta-integral of the action excess 2<S>_u - <S>_(2u); the group and the dimension enter only through beta_(K+1) - beta_K > 0 | (MONO-Delta) `gap-phys-seed.md` L351; route RB; row 708 4.5 (`gap-mid-max.md` L184); my row 1517 Proposition VOL (`gap-r11-tool-design-fable.md` L112-L145) | "on two boxes it is a block step at order-one coupling, a closed line" |
| Level form: the step is positive when every low level e_i(l) = l E_i(l) grows with l; by Hellmann-Feynman this is electric excess >= magnetic excess per level (virial) | (VIR_K), Theorem TR of row 708; rows 1636-1639 ((E1) band); `gap-agy-seed-approaches-neon.md` L71 | open; three ways failed (row 708 4.4) |
| Stochastic localization with link tilts (a frozen fundamental Higgs field; the posterior of a noisy observation of the links; Nishimori line); Poincare constant <= exp(integral of the posterior covariance norm) | route LT of `gap-crux-exercise2-max.md` L338, L525-L545 (LT1, LT2); row 968 (`gap-avgcurv-max.md`); `gap-afield-a-max.md` L183, L337 | supremum form false; typical-tilt form "open, no supplier" |
| Rigorous step-scaling certificate for a torus-ratio coupling (finite computation plus control of lattice artefacts) | 41 files name step scaling; Class I of `gap-phys-seed.md` L18; A5 (STEP) `gap-skeleton-max-b.md` L172-L178 | "each candidate step is as hard as the seed" (row 858 D1) |

`library/open-core.md`: no entry for any of the five (it holds the existence chain). This is the fifth blind band pass by this model family that returns only on-file engines (rows 1386, 1402, 1517, 1706/1818 before it). I stop blind search here and use the remaining effort on the design and on one component that can be built.
