# AxiomMath/LeanEval-solutions: method-transfer reading (lead, 2026-12-01)

Source: github.com/AxiomMath/LeanEval-solutions, read at the head pushed
2026-12-01 20:09Z (README, file tree, `stacks/LeanEval/DirichletWeyl/WeylBoundDraft/BesselI.lean`
and `BesselIOrder.lean` statement lists). The lead did not build the projects.

## What it is

Axiom's Lean 4 (v4.35.0) proofs of eleven LeanEval problems. The README states
that each depends only on propext, Classical.choice and Quot.sound.
- On Mathlib and Axiom's Stacks library: Weil conjectures, Ramanujan for tau,
  the Petrow-Young Weyl bound for cube-free Dirichlet L-functions,
  Kollar-Lieblich-Olsson-Sawin, Sawin-Shusterman, Faltings.
- On Axiom's CFSG corpus: profinite rigidity of PSL(2, Z[omega]), 5-transitive
  groups, Nikolov-Segal, Ore, Schreier. Each comes twice: with the classification
  proved, and with it as a hypothesis (`SolutionConditional.lean`).

## Transfer to the crux (the order-one running-coupling estimate, ExpClusters)

None of the mathematics transfers. The problems are arithmetic geometry,
analytic number theory of automorphic forms, and finite group theory. No
multiscale, cluster-expansion, renormalization-group or gauge-theory estimate
appears. The Petrow-Young moment method (Kuznetsov formula, Kloosterman sums,
Bessel transforms) relies on the spectral theory of GL(2) automorphic forms;
our band estimate has no such structure.

## Usable infrastructure (not on the crux)

1. **Bessel I in Lean.** `besseli nu x = normalization * integral over (-1,1)
   of exp(x u) (1-u^2)^(nu-1/2) du` (the Poisson form). Proved facts include
   the derivative, the order recurrence and continuity. At nu = 1 the weight is
   sqrt(1-u^2), the SU(2) Haar density of a class function in u = cos(theta).
   Our strong-end certificates (`lean/strongedge/WideEdge438.lean`,
   `besselRaw`) bound the POWER SERIES of I_n by rational intervals, and the
   step "series = SU(2) plaquette character integral" is classical and not in
   Lean. This library is a starting point for putting that step in Lean.
   Missing piece: the series expansion of the Poisson integral (none seen in
   the two files read). Effect: the 123/250 endpoint certificate becomes more
   fully formal. It moves no crux item.
2. **Conditional form.** `SolutionConditional.lean` states a big theorem as a
   hypothesis and builds without its proof. Our conditional Lean consumers
   already use this pattern.
3. **Scale.** The solutions contain AI-produced Lean of about 0.1-1.5M new
   lines per problem (README table), on Annals-level analytic proofs (Weyl
   bound: 338K new lines). This is evidence that a long analytic proof, such
   as a finished multiscale argument, could be formalized by AI. It is not
   evidence about our open estimate.

## Decision

No lane launched. If the strong endpoint is posted, a Lean bridge from the
series to the Haar integral (item 1) is a candidate pre-post task.
