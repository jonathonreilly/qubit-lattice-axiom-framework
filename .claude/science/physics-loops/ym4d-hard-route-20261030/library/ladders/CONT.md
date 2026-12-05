# Ladder CONT: certified continuation in the coupling ("chop the range, prove each piece")

Owner, 2026-11-28: "So if we chop up the range into finer pieces and prove each works we close the crux? Is there a math method of doing that with finer and finer resolution?"

Target: extend the checked strong-coupling large-N results (planar uniqueness for 0 <= beta <= 19/200, row 1720; loop-equation contraction to b <= 23/250, row 1726) upward in the coupling, interval by interval, with each interval closed by an exact certificate (Newton-Kantorovich or contraction certificate at grid points, plus an exact Lipschitz bound in the coupling that covers the gap between grid points), until the method reaches its natural end (a proved obstruction, a phase transition, or order-one coupling).

| Rung | Statement | Status | Row | Gate |
|---|---|---|---|---|
| CT1 | Design: the certificate at one coupling (finite loop set, exact arithmetic, tail bound) and the Lipschitz-in-coupling bound that covers an interval; volume uniformity via a finite-size criterion | done (unchecked): interval certificate; monotone tests need no grid; missing input is a bound on all solutions per interval | 1749 | check 1750 HOLDS |
| CT2 | First step: one interval above 19/200 (or above 23/250) certified exactly | done and CHECKED (check 1750): uniqueness to beta <= 193/2000, margin >= 3057/10^6, pending Lean | 1749 | Lean |
| CT3 | The march | mapped (row 1749): present test ends near 0.0966, caps stop at 0.106-0.107, identity-tail tests have a PROVED wall at 1/6; beyond needs signed certificates and the open tail lemma | 1749 | |
| CT4 | Scale chopping (the other axis): finitely many order-one renormalisation steps as certified computations, joined to Balaban's weak-coupling steps (ladders CARRY, LANGEVIN LV4-LV5) | DESIGNED (row 1751, unchecked): carry X preserved exactly by exact-marginal blocking (budget spent once); infeasible with release constants (2^2803 weak steps; the count is conditional on a decrement range and FAILS as a lower bound per check 1752; closure by count is a GAP [scope per check 2026 (W2)]); Theorem 2L: no second well for the SU(2) two-link block, two wells for U(1) | 1751 | check 1752: X transport, step count (corrected), Theorem 2L HOLD; the 2^2803 weak-step claim FAILS (floor is not an error constant) |

Row 1749 finding: coupling chopping cannot reach the continuum; the SU(2) target needs scale chopping (CT4).

Kill test (row 1753, unchecked): a second well of the SU(2) frustrated coarse-plaquette block exists at coarse holonomy -1 with tuned outer staples (exact certificate); barriers small (about 0.05 beta, floats); order-one steps not killed; open: p_plaq.
