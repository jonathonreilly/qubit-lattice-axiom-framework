# Phase H report (Claude Opus synthesizer)

## 0. Provenance
- **Record:** `b819e8b75`. LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **Authors:**
  - Codex astra wrote rows 2225-2227, 2232, 2233, 2240 and 2242, and the checks 2228, 2229 and 2231.
  - luna wrote the readings 2223, 2224 and 2230.
  - Fable wrote 2235 and 2237.
  - Opus wrote 2234, 2236, 2238, 2239 and 2241.
- **Checked:** only 2228, 2229 and 2231 are checks. 2235 and 2241 have no check yet.

## 1. Result
- **No endpoint moved.** The strong endpoint is still 0.8160. The weak floor is still 2^2800.
- **The crux splits into two sectors.**
  - Charged sector: a bracket mechanism exists, and weak-coupling lemmas exist.
  - Neutral sector: there is no mechanism anywhere in the record.
- **Row 2241 (Theorem K, unchecked):** a small stiffness alone cannot exit, even uniformly over coupling profiles. The row-1953 twin meets the same bound. A monitor is not a control.
- **Row 2235 (unchecked):**
  - Exact charge formula: H = (4d/3n) Σ j(j+1) p_j, with a_j ≥ 0.
  - The fixed-box short step is false at small stiffness. The cause is an adjoint state bound to the wall.
  - In U(1) the same ratio goes to 0, so the obstruction is non-Abelian.
- **Checks 2228, 2229 and 2231 passed,** with corrections. Row 2229's result holds only in its local scope.
- **The four direct neutral attacks (2234, 2236, 2237, 2238) each ended at a restatement.**

## 2. What the results settle
- **Engine (rows 2225 and 2226):** these are weak-coupling lemmas only. Row 2226 reaches heights r ≤ β^γ with γ = 1/(2·10⁹), far above the 2^2800 floor. The E7 reach still holds.
- **Exit (row 2241):**
  - Lemmas MIX, FS and TW, Theorem K, the mixture principle, and the necessity of a neutral bound χ (cited).
  - The first unproved step (FU) has a charged half (pin-insensitivity) and a neutral half (a form of the gap).
  - Homogeneous-only exits are still alive while the monotonicity question (M) at L115-119 is open.
- **My argument X5 (not checked):** every known in-class counterexample has log w convex in x. Wilson is log-linear. This gives the candidate exit: a small charged response plus log-concavity. Schwinger-Dyson identities alone are circular (row 2234).
- **Charged side:**
  - Row 2239 gives Theorem CT. Its Example B shows that neutral seeds do not control electric flux, so the electric-flux suppression input (EF) is a separate need.
  - My argument W5 (not checked): F_d(−1)/F_d(1) = 1 − 2p_half, with p_half ≤ (n/d)H. A slab-to-torus bridge is still missing.
  - Row 2242 shows the period spread is o(N^{9/10}).
- **Junction:** closed locally (K1, checked). The global form is the crux itself.
- **Literature (row 2230):** Kanazawa generalized Tomboulis-Yaffe to SU(N). Whether the mixed-action endpoint is critical or tricritical is contested.
- **Carbon's plan:**
  - Track IIA: dressed form L. It is gated on a harmonic residual, which would force about 10^10 shells.
  - Track IIB: step scaling.
  - Track I: UV spine.

## 3. Shape of the problem
- The UV side is done at Gaussian order.
- The window of order-one coupling splits into a charged sector and a neutral sector.
- **The missing tool:** a class of effective gauge measures that does five things:
  - it contains Wilson;
  - the blocking step reproduces it;
  - it excludes plaquette-level mixtures;
  - it shows the charged response falling;
  - at its small members, it gives the neutral sector.

## 4. Consensus
- **C1.** The neutral sector is co-equal with the charged sector.
- **C2.** Neither sector can be reached from the other alone.
- **C3.** Non-Abelian structure helps (brackets) and hurts (the adjoint wall state).
- **C4.** Restatements are not progress.
- **C5.** The engine is proved at Gaussian order only.
- **C6.** Carry, blocking and stress work waits on the crux.
- **C7.** Effective-action Kotecky-Preiss is terminal on the strong side.
- **C8.** Every exit must carry a neutral quantity that detects mixtures. This depends on the 2241 check.
- **C9.** The fixed-box short step is dead. Only wide boxes at order-one stiffness remain. This depends on the 2235 check.

## 5. Disagreements
- **R1.** The method for the engine.
- **R2.** Where the neutral input comes from: a property of Wilson, a whole-measure tool, or the charged sector.
- **R3.** Carbon's Track I allocation. This is deferred to the owner.
- **R4.** When to start full-field work.
- **R5.** Whether form L can end with a finite certificate.

## 6. Line accounting

| Line | State | Next |
|---|---|---|
| Short step | Repair round due (rule 13(g)) | window-step |
| Exit | Round 2 | neutral-exit, with check-mixture |
| Long step | Killed (K4) | Repair held |
| Signed pressure, purity, local spectral, exact blocking | Killed (K4); last failure K3 | Idle; no repair without a mechanism |
| Junction | Closed within the checked local scope | — |
| Carry | Dormant | — |
| Full field | EF bridge now; the rest deferred | flux-bridge |
| Form L | GUIDE round | window-tool |

The checks of rows 2241 and 2235 run now under rule 12(g).

## 7. Briefs and order
- **Run order and providers:**
  1. neutral-exit (OpenAI)
  2. window-step (OpenAI)
  3. check-mixture (OpenAI)
  4. check-wallcharge (OpenAI)
  5. window-tool (Anthropic)
  6. flux-bridge (Anthropic)
  7. lit-neutral (OpenAI, luna)
  8. open-crux (either provider, newest strongest model)
- **If only some slots are free:** start check-mixture, check-wallcharge, neutral-exit, window-step, window-tool, lit-neutral, flux-bridge, open-crux, in that order.
- **Decision rules** are listed in `index.md`. For example: if Theorem K fails, re-brief the exit as stiffness-only. If Theorem 2 fails, re-brief window-step and flux-bridge.

**Owner decisions needed:**
- Whether to adopt the two-sector frame.
- R3 (Carbon's Track I allocation).
- Whether to keep the idle lines idle.
- Whether a counterexample in neutral-exit closes the whole stiffness route or only its exit.

## 8. Charter answers
- **Shape:** UV control exists. The window of order-one coupling is the problem, in two sectors.
- **Essential difficulty:** a neutral, mixture-detecting control at physical size.
- **Routes:**
  - Stiffness plus a Wilson-specific property (fast decision).
  - The whole-measure open-cell tool.
  - A slab-to-torus flux bridge for the charged half.
  - An open attack on the entrance.
- **First steps:** the eight briefs.
- **Early signs a route is wrong:**
  - a model in P's class that meets (H) and fails the entrance;
  - a harmonic shell residual in form L;
  - the tall-slab floor entering every window.
- **What not to spend on:**
  - restatements;
  - bare-β increments of Kotecky-Preiss;
  - carry, blocking or stress work before the crux;
  - repairs of K4 lines without a mechanism.

## 9. Not checked in this synthesis
- X5 (log-convexity of the counterexamples) and W5 (the slab centre-twist identity) are my own arguments. The flux-bridge brief asks its prober to verify W5 first.
- I did not verify the log-convexity of row 1948's weight.
- I relied on Carbon's estimate of about 10^10 shells. It agrees in order with r₀ ≈ 60A²/ε*² from row 2045 (6)-(7).

Two errors in the record:
- Row 2235's note (section 8) names its code folder `cmteg-shortstep-fable/`. The real folder is `LANE/ym4d-cmteg-shortstep/`. The check-wallcharge brief says so.
- Several of my draft lines said the strong-coupling range covers "large even tori". FINISH.md L72 says "every rectangular 4D torus with all periods even and >= 26". I corrected this in the briefs.
