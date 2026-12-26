# T21. The untried inequality of round 97: two exact tests (23 December, second pass)

The inequality is (2) of `_astra-thread/research/mass-gap/ym4d-20261215/followup/outside97c.md`, lines 26-40, in the repaired form of lines 154-158 and 183 (windows indexed by integer base points, gauge term q = beta) and also with the extra conditions (11), lines 160-166.
It must hold for every value of the outer links. The thread asks to "seek an adverse pin before attempting the uniform bound" (`parts/gap--slow-sectors.md` line 781). Here is one.

## 1. SU(2), weak constant outer field

Outer links: U_2(x) = exp(i sigma_3 f x_1), all others 1. Every plaquette in the 1-2 plane is exp(i sigma_3 f), all others 1. This field solves the lattice equations of motion exactly.
For small f it is the only minimum of the action with these outer links, up to gauge transformations inside: at f = 0 the flat field is the only one, and its Hessian is positive across the gauge orbits.
So for beta -> infinity at a fixed window the conditional measure concentrates there, and the left side of (2) becomes beta <a, Mtilde a> + O(1), with Mtilde taken at this field.

At f = 0 the lowest eigenvalue of Mtilde on the core is exactly 0. The eigenvectors are the window function times a constant field (this is the cancellation described in line 158).
A weak field shifts it at first order by the spin term of the Hessian, -2 F. For the components of colour +-1 with a_1 +- i a_2 aligned with the field this is -4 f. The positive terms are of second order, f^2 m^2.
So the lowest eigenvalue is about -4 f for every window.

`pin.c` computes it (Lanczos; the Hessian was checked against second differences of the action on random links). In units of beta, with f (m+2b)^2 = 5:

| m | b | f | plain Hessian on the whole region | Mtilde on the core | with the conditions (11) | -4 f |
|---|---|---|---|---|---|---|
| 3 | 1 | 0.2000 | +0.397 | -0.848 | -0.845 | -0.800 |
| 4 | 2 | 0.0781 | +0.208 | -0.317 | -0.316 | -0.312 |
| 6 | 3 | 0.0347 | +0.108 | -0.138 | -0.137 | -0.139 |
| 8 | 4 | 0.0195 | +0.066 | -0.077 | -0.077 | -0.078 |

All runs: `pin-scan.log`. These have h = 0. A positive h only lowers the value (m = 6, b = 2, h = 0.1: -0.208 instead of -0.198).

**Result.** For every fixed window (m, b) the inequality is false for all sufficiently large beta, for every h >= 0, also in the weaker form with (11).
The test field has to be a smooth vector field on all of field space: carry the constant vector from an outer link along fixed paths, as in section 4b of the note. Its derivatives cost O(1), which is small against 4 f beta.

**What this does not settle.** The window must grow with beta, up to physical size, m about 1/a. Then f is about 5/m^2 and the term 4 f beta is no longer large against 1. In perturbation theory all other terms have the same form with an extra factor 1/beta, so the sign should stay negative as long as the window is short compared with the correlation length.
For longer windows a weak outer field no longer reaches the core. There the only argument is the slow topological charge (`work/t14/topology-count.md`).

## 2. The U(1) analogue is false at every beta, also where there is a gap

Take compact U(1) links, the same action and the same windows. The circle has no Ricci term. Take a = (window function) times (a constant), on the links of one spatial direction only. Its derivatives vanish.
Average (2) over the outer links of a large torus and let p = E cos(theta_p) > 0. The diagonal gives 6 beta p + 2 q. The neighbours across the two spatial directions give -4 beta p, those across the time direction -2 beta p cosh(h), the collinear ones -2 q; the window factors cancel exactly.
The sum is -2 beta p (cosh h - 1) < 0 for every beta > 0, h > 0, m, b and q. But compact U(1) has a gap at small beta.
So the inequality asks for much more than a gap. In the known strong-coupling range for SU(2) it holds only because of the curvature term 2|a|^2 of the group.
