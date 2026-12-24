# T21. The untried inequality of round 97: two exact tests (23 December, second pass)

The inequality is (2) of `_astra-thread/research/mass-gap/ym4d-20261215/followup/outside97c.md`, lines 26-40, in the repaired form of lines 154-158 and 183 (windows indexed by integer base points, gauge term q = beta) and also with the extra conditions (11), lines 160-166.
It must hold for every value of the outer links. The thread asks to "seek an adverse pin before attempting the uniform bound" (`parts/gap--slow-sectors.md` line 781). Here is one.

## 1. SU(2), weak constant outer field

Outer links: U_2(x) = exp(i sigma_3 f x_1), all others 1. Every plaquette in the 1-2 plane is exp(i sigma_3 f), all others 1. This field solves the lattice equations of motion exactly.
For small f it is the only minimum of the action with these outer links, up to gauge transformations inside: at f = 0 the flat field is the only one, and its Hessian is positive across the gauge orbits.
(At the larger f of the table below it is still the lowest minimum. For (6,3), (8,2) and (8,4) the checker found a second local minimum, higher by 16.3 to 16.6.)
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
The test field has to be a smooth vector field on all of field space. For (2) alone it is enough to carry the constant vector from an outer link along fixed paths, as in section 4b of the note.
For (11) that is not enough, because (11) asks for a gradient. The checker filled this gap: gauge transformations at the inner vertices act freely, so by the slice theorem every covector A at the constant field with B A = 0 at the inner vertices is the gradient there of a smooth gauge-invariant function u. Then (window) x e^chi x grad u satisfies (11) exactly.
In both cases the derivatives cost O(1), which is small against 4 f beta.
No other price q and no other family of windows helps. The factors 1/c cancel in the sum over the window positions, so the unstable mode of a weak constant field gives a negative sum for every q and every window (`work/attack2/h10/report.md` section 2; I followed the step).

**What this does not settle.** The window must grow with beta, up to physical size, m about 1/a. Then f is about 5/m^2 and the term 4 f beta is no longer large against 1. In perturbation theory all other terms have the same form with an extra factor 1/beta, so the sign should stay negative as long as the window is short compared with the correlation length.
For longer windows a weak outer field no longer reaches the core. There two other arguments remain.

1. One small instanton inside the window (found by the checker). Let r be its size, much larger than the lattice spacing and much smaller than m. Moving it costs no action, so its translation mode is a zero mode of the plain Hessian and is already localized.
   The window factor 1/c then costs -8 beta (1/cos(pi/(m+1)) - 1), about -40 beta/(m+1)^2, and nothing compensates it. (My own count: the diagonal terms give 8 beta, the links to neighbours give -8 beta altogether, and only the second part carries the factor.) For m = 8 this is -0.513 beta. The computed values for r = 2 to 3 are -0.43 to -0.51 beta, and with (11) -0.42 to -0.50 beta.
   I ran the checker's program for r = 2 and other windows (`rerun/inst-scaling.log`): m = 6, 8, 10, 12 give -0.777, -0.493, -0.349, -0.265 beta; the count gives -0.879, -0.513, -0.338, -0.239 beta. For small m the instanton is not small against the window. For large m the lattice adds a little, because an instanton of size 2 can still shrink (about -0.04 beta for r = 2).
   The terms of order one are C/r^2 with C below 1 (estimate). So the total is negative at large beta for a window and an instanton of fixed physical size, for every q and with every outer field. Without (11) the tilt costs a further -beta h^2, so there the argument covers windows of any length.
2. The slow topological charge (`work/t14/topology-count.md`). It is needed only for the version with (11) in still longer windows.

These are arguments, not proofs.

## 2. The U(1) analogue is false at every beta, also where there is a gap

Take compact U(1) links, the same action and the same windows. The circle has no Ricci term. Take a = (window function) times (a constant), on the links of one spatial direction only. Its derivatives vanish.
Average (2) over the outer links of a large torus and let p = E cos(theta_p) > 0. The diagonal gives 6 beta p + 2 q. The neighbours across the two spatial directions give -4 beta p, those across the time direction -2 beta p cosh(h), the collinear ones -2 q; the window factors cancel exactly.
The sum is -2 beta p (cosh h - 1) < 0 for every beta > 0, h > 0, m, b and q. But compact U(1) has a gap at small beta.
So the inequality without (11) asks for more than a gap. For SU(2) at small beta it holds because one-forms on the sphere S^3 cost at least 3 (1 from the derivatives and 2 from the curvature term). On the circle both are zero.
This example says nothing about SU(2) with (11). The field a satisfies (11) as written, but it is not the gradient of a function on the circle. On SU(2) that cannot happen.

## 3. What the fresh check changed (`work/attack2/h10/report.md`)

- Its own program gives the same table, digit for digit. I ran it again (`rerun/quick.log`), and its Monte Carlo programs with another seed (`rerun/mc.log`). All numbers agree within their errors: with the constant outer field and (11), (3,1): -7.3(3) at beta = 10 and -1.9(2) at beta = 3; trivial outer links without (11): -1.59(2) at beta = 10; the charge needs 3.5(1), 9.9(6) and 35(5) sweeps at beta = 2.3, 2.4, 2.5.
- It corrected three statements of the first version of this file: the test field for (11), the sentence that the slow charge is the only argument for long windows, and the reason why the inequality holds for SU(2) at small beta. The text above is the corrected one.
- It tested the inequality at finite beta with all terms, by Monte Carlo along Langevin paths (upper bounds on k, m = 3 to 8). With the constant outer field the bound fails at beta = 10 and 4 for (m,b) = (3,1), (4,1), (4,2) and (6,1), also with (11), and for (3,1) still at beta = 3.
  Without (11) it fails even with trivial outer links (m = 3 to 8, beta = 10). With (11) and trivial outer links no failure was seen (m = 3).
- Two weaker statements are not refuted. (a) The inequality with (11) at one fixed beta, with h falling like a^(5/3). It would give a gap of the lattice theory at that beta. The length 1/h is then a^(-5/3), too long even for the outside theorem of section 1.1 of the review, which allows a^(-3/2).
  (b) An inequality of the same kind for another link dynamics, in which small instantons move faster. The cut into windows has to be derived anew, and nobody has a way to prove it.
