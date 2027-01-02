# (PATH): kill rules, written before any run (23 December, 10:25)

Statement under test. Couplings: plane (01) has beta e^u, plane (23) has beta e^-u, the four mixed planes beta.
(PATH): for beta >= beta_0(G) and D >= 2, Phi(D; beta, u) = 16 log Z(D) - log Z(2D) is nondecreasing for u >= 0.
u = 0 is the isotropic lattice. For large u the system is 2D O(4) sheets on the (01) planes, coupling beta.

Rules.
P1 (exact, beta to infinity). At tree level Phi(D;u) - Phi(D;0) = -3 { 16 S_D(u) - S_2D(u) },
   S_D(u) = sum over k nonzero of log( e^{u/2} A + e^{-u/2} B ), A = k0^2 + k1^2, B = k2^2 + k3^2 (lattice momenta).
   KILL for all weak couplings at that D if the slope is negative at some u > 0 for a D >= 2 beyond rounding.
P2 (Monte Carlo, SU(2)). Phi'(u) = (2D)^4 { [beta e^u e01 - beta e^-u e23]_D - [same]_2D }.
   KILL at that beta if Phi'(u) is below zero by more than 3.5 standard errors at any measured point, D = 2 or 4 (repeat once with
   another seed before calling it).
P3 (control). U(1), Wilson action, beta = 1.05 to 1.10 (4D Coulomb phase, 2D XY disordered): the slope must turn negative at some u
   when D is large enough. If the code cannot see it, P2 says little. Also: Z_2 where the exact transition points are known.
P4 (scope). Even if P1 to P3 pass, (PATH) is a sign law like (MON-L) of row 1072 with no mechanism. A pass does not make it a line
   worth a long run; it only makes it a better-formed statement than (SHEET).

## Addendum P5 (23 December, 10:40, before the calculation)

In boxes much larger than the correlation length Phi is a decreasing function of D a_par / xi (the short sides). At weak coupling
ln(xi/a_par)(beta, u) = 2.692 (beta + c(u)) + slowly varying, with c(u) a one-loop number: the difference of the one-loop coefficient of the
mixed-plane field strength for a wave along a (01) direction, on the anisotropic and on the isotropic lattice.
Known in advance: c(0) = 0; c'(0) = (1/4)/2.692 = 0.0929 (geometry: a_par = a e^{-u/4} and a is stationary at u = 0);
c'(u) -> (1/2)(11/(3 pi^2) - 1/pi) = 0.0266 for large u. These three are checks of the program.
Rule P5: KILL (PATH) at weak coupling for D >> xi if c(u) decreases anywhere on u > 0.

## CORRECTION to P5 (23 December, 11:35)

P5 as written tests the wrong number. It used the one-loop shift of the MIXED planes only. The Lambda parameter is set by the average of the
shift over the six planes; the part of the shift that breaks O(4) and is not a change of geometry (c01 + c23 - 2 c_mixed) dies out along the
flow (it is a (2,0)+(0,2) operator F+F+, coefficient of the action falls like beta^(7/11) relative to the main term). My program also left
out the neutral fluctuation, which is constant on the mixed planes and not on the others. Challenger C found this. Redone with my own wave
program for all planes plus the neutral part (`planes3.py`), log[m_par(u)/m_par(0)] for beta to infinity at fixed u:
  u      SU(2) mine / challenger     SU(3) mine / challenger
  0.81   -0.1674 / -0.1691           -0.1605 / -0.1622
  1.39   -0.2505 / -0.2513           -0.2312 / -0.2321
  3.01   -0.3645 / -0.3661           -0.2917 / -0.2934
  4.61   -0.3969 / -0.3977           -0.2620 / -0.2629
Slope for large u, per unit of u: (1/2)(-1 + pi (8 - 4/N^2)/22) = -0.0002 for N = 2, +0.039 for N = 3 (I derived this by hand from the 2D
stage: c01 no log, c23 = -(N^2-1)/pi per log, c_mixed = -N^2/(4 pi) per log).
Rule P5 applied to the right number: SU(2) PASSES with almost no margin (7 pi/22 = 0.9996 < 1). SU(3) and above FAIL: (PATH) is false for
every large beta in boxes much larger than the correlation length.

## Addendum P6 (23 December, 13:40, before the run)

Repeat, with a program of my own, of the point on which the second argument against (PATH) rests: SU(2) on Ls x Ls x T x T at couplings
(B, B, 0) for the planes (01), mixed, (23). S_p = average of W_p = (1/2) tr U_p over the (0,1) plane, for each transverse plaquette p.
Binder ratio 1 - <S^4>/(3 <S^2>^2), averaged over p. No cluster updates; the ratio does not see the sign of S_p.
Rule P6: the argument is CONFIRMED at this level if at T = 4 the ratio falls from Ls = 16 to Ls = 32 at B = 4.4 and rises at B = 7
(by more than three standard errors each), and the same at T = 2 for B = 3.6 and 4.6. If it falls at both values of B, the argument is
not confirmed and the text must say so.
