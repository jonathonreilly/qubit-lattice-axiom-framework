# Check of the count behind "the finite-box inequality of round 97 should be false at large beta" (my own, 23 Dec)

The inequality (2) of outside97c.md implies (5): the gradient of L^(-1)F decays like e^(-h j), L the generator of the link Langevin dynamics. Its localization needs a rate of at least about beta h^2, so a^2 (times powers of beta) at h = g a. With the extra conditions (11) the needed rate is smaller, D h^2, where D is the diffusion constant of the slow object; D = 1/(2 pi^2) for one instanton. The power a^2 is the same (`work/attack2/h10/report.md` section 4; I re-derived both rates).

Topological charge in this dynamics, SU(2), Wilson action:
- one instanton weighs exp(-8 pi^2/g^2(a)) = exp(-2 pi^2 beta) per site; with a = exp(-(3 pi^2/11) beta) this is a^(22/3). (b_0 = 11 N/3 = 22/3.)
- the size rho moves diffusively with stationary density proportional to rho^(22/3 - 5) d rho; the flux through small sizes is dominated by the smallest sizes, because the integral of rho^(5 - 22/3) diverges there.
- on the lattice the action of a small instanton is lower, S(rho) about 2 pi^2 beta (1 - a^2/(5 rho^2)); the narrowest point is then at rho about sqrt(beta) a. That changes only powers of beta. Low-action dislocations at rho about a do not help to reach larger sizes.
- so the charge changes at a rate a^(22/3) per site, a^(22/3 - 4) = a^(10/3) per physical volume and unit of dynamics time.
Since 10/3 > 2, the charge is slower than a^2 at large beta. The inequality then fails for every g > 0.

This is semiclassical. It is not a proof.

Measured by the checker in boxes of about the same physical size (SU(2) heat bath, L = 6, 8, 12, 16 at beta = 2.3, 2.4, 2.5, 2.6): the charge needs 3.5(1), 10.2(5), 36(3) and 113(26) sweeps. That is a^(-3.5(3)); a^(-2) would give a factor 7 over this range, not 32 (`work/attack2/h10/topo.log`, `topo2.log`).
