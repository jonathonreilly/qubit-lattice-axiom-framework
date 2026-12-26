# The weaker target (24 December 2026, updated 05:50 UTC)

A. Canli (github.com/arhancanli/yang-mills-mass-gap, two-cutoffs/TWO_CUTOFFS.md, 22 December 2026) compares one physical box at two lattice spacings in the November 2026 construction of OpenAI. Consequence: a bound on the lattice correlation length may overshoot the true exp(2.692 beta) by any power below 3/2, and the continuum limit still has a gap.

What is now enough, for SU(2) and the Wilson action. Let Z(n1,n2,n3,n4) be the partition function of the periodic box and

    p(r; beta) = 2 log Z(r,2r,2r,2r) - log Z(2r,2r,2r,2r).

There is a fixed sigma < 9 pi^2/22 = 4.0376 such that for arbitrarily large beta_0, every beta in the window [beta_0, beta_0 + log beta_0] has some even r with 4 <= r <= exp(sigma beta) and p(r; beta) <= 2^(-12). The size r may depend on beta in any way.

Status: a model of another provider checked it line by line (library/carbon-check-twocutoffs.md). Result: it holds after small repairs that are written out there, for trajectories of the construction with a suitable schedule, given the theorems and one-step estimates of the November text. One input is used from the prose of that text and not from a displayed formula (the step depends Lipschitz-continuously on its linear kernels). The displayed condition above is that checker's own sharpening and has had no second reader; it uses the same argument. Nothing here proves the inequality itself. The test with weakly coupled U(1) stays as it was: the condition fails there.

Two older ideas are relevant again because their loss is now allowed: a decimation step with scale factor 3 (length about exp(3.708 beta), library/opus56-attempt.md) and a comparison with two-dimensional O(4) sheets (length about exp(3.142 beta), library/opus56-exercise-2537.md). Their key inequalities are unproved.
