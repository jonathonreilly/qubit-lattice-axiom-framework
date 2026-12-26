# Second test of the 2D -> 4D comparison: hard-constraint weights for U(1) (written before any run of this model)

Weight w(t) = 1 for |t| <= t0, 0 otherwise. It equals w^(c beta) for every c beta > 0, so no rescaling of the coupling can help.
Let T2 = the largest t0 at which the 2D nearest-neighbour model is still in the massless phase, T4 = the largest t0 at which the
4D gauge theory is still in the Coulomb phase.

Rule, fixed now:
- T2 < T4 (clearly, with both sizes agreeing): for t0 between them the 2D model is massive and the 4D theory has no area law, so a
  comparison valid for ALL class weights is false for every c. A proof must use the exponential (or Villain) form of the weight.
- T2 >= T4: no conclusion against weight-blind proofs from this family.
- Differences below 0.05 rad count as "undecided".

Known in advance: on the square lattice a vortex needs t0 >= pi/2 = 1.571, and on the hypercubic lattice a monopole needs t0 >= pi/3 = 1.047.
So T2 >= 1.571 for certain; T4 >= 1.047 for certain.

Method. 2D: Wolff cluster with random reflections (a bond is frozen when reflecting one end alone would break the constraint), sizes 32, 64,
128; massless while M^2 L^(1/4) does not decrease with L (eta <= 1/4). 4D: Metropolis from a cold start, sizes 6 and 8; Coulomb phase while
the mean modulus of the Polyakov loop does not fall like L^(-3/2). Validation: Wilson action must give 1.12 in 2D and about 1.01 in 4D by the same
observables.

## Change of method after the first coarse run (stated before the second run)
- 2D: the first version counted whole-lattice flips as sweeps, and L = 128 was not equilibrated (cold start, m^2 larger than at L = 64). Now
  each step is 4 local Metropolis sweeps plus 3 clusters, and a disordered start is run as well. Those L = 128 numbers are discarded.
- 4D: a second start is added: a random configuration relaxed under a growing penalty until no plaquette violates |t| <= t0. The scan is
  extended to t0 = 3.1. The rule above is unchanged.
- 4D: the two starts disagree between about 1.9 and 2.2 (first-order behaviour), so the stable phase is read off from a half-ordered,
  half-disordered start (stated before that run), at sizes 6 and 8. T4 is where the winner changes.

## Second change of method (after seeing the runs above; the runs they replace are discarded)
The Metropolis step was at most 0.55 pi. Under a hard constraint |t| <= t0 a plaquette angle can pass through pi only in one jump of size at
least 2 pi - 2 t0, so for t0 < 2.28 the monopole number of every cube was exactly conserved and the 4D runs were not ergodic (constraint_coarse.log,
constraint_4d.log, constraint_4d_half.log are therefore void for t0 < 2.28). The 2D code had the same defect in its local moves; only its few
cluster moves could change vorticity. Replacement: exact heat bath, i.e. the new angle is uniform on the whole set allowed by the neighbours,
which may be disconnected when t0 > pi/2. Check: must agree with the old code at t0 >= 2.5, where that one was ergodic. The rule is unchanged.
