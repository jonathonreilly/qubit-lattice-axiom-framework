lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T15:46Z

# gap-middle-arch-fable (FINISH row 1924): middle-band architectures against TWIN and the finite-probe matching

Started 2026-11-30T03:46Z (date -u), pinned at commit c4b427098. Written section by section; the last section says where the work stopped.

Labels: PROVED (argument written here in full), CITED (file and line), ARGUED (argument with a named gap), GUESSED.

## 0. Status log

- 2026-11-30T03:46Z: file opened; reading the brief sources.
- Read to the end: `library/gap-band-ledger-opus.md`, `library/ladders/SU2.md`, `library/ladders/README.md`, `library/gap-middle-fable.md` (Theorem TWIN), `library/gap-middle-number-astra62.md` (row 1921); the verdict tables and Step 7 of the two checks (rows 1917, 1923); FINISH rows 1900-1924.

## 1. The question and the constraints, in my words

The target of the lane is clustering (or a seed) for the 4D SU(2) Wilson weight along the calibrated couplings (check 1909). The middle is bare coupling between the strong edge (0.52021 height, 0.4838 wide, effective-action ball 0.44) and the existential weak floor (above 2^2800).

Proved constraints that a middle architecture must respect (all CITED, checked by the other provider):

- (O1) Theorem TWIN (`library/gap-middle-fable.md` L68-L72; check `library/gap-middle-fable-check-astra62.md` L165). The weights exp(J phi_q), q >= 10^280, are one-well, reflection positive, positive-character SU(2) weights in four dimensions with a first-order transition at J_t.
- (O2) Finite-probe matching (`library/gap-middle-number-astra62.md` section 5, L190-L196; check `library/gap-middle-number-astra62-check-opus.md` L294). At any fixed beta > 0 there are coexisting weights W_q in the same class that equal the Wilson weight on any prescribed finite list of L^2 one-face probes and of off-identity derivatives. They converge to Wilson in Haar L^p, p < 2.
- (O3) Size separation only (check 1923, Step 7, L245-L276): the proved Wilson numbers at beta = 2 (mean plaquette at least 0.1886 from ORD-S, at most 8123/9999 from ISO-SD) exclude a TWIN-sized jump, not a small jump.
- (O4) The consumer needs the statement along beta_K -> infinity (check 1909), and the only effective-action strong endpoint is the ball of row 1912 at 0.44 (check 1916).
- (O5) Weak side: no explicit repeatable step (FLOOR ladder; CURV-L guide kappa 47.8 above its kill line 43, row 1913).

What (O2) leaves unmatched (CITED: `library/gap-middle-number-astra62.md` L431-L437): the curvature at the identity, the peak value, the ratios of off-identity values to the peak, the cap number (18), and many-plaquette laws.
