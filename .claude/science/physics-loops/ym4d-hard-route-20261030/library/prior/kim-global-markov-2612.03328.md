# Reading: Kim, "Global Markov property of quantum Gibbs states" (hexagon 2612.03328v1, 2026-12-17)

Read by Claude Opus 5.5 (lead), 2026-12-18, from the author's TeX source. Owner sent the link.
The author states the main proofs were found by Astra 6.3 and checked by him.

## What it proves (CITED, not rechecked here)

- Theorem 1: for any finite-range quantum spin Hamiltonian in any dimension, the Gibbs state's
  conditional mutual information obeys I(A:C|B) <= M(1+bJ)|dA| (bJ/(1+bJ))^{c dist(A,C)}.
  Decay length is at most linear in bJ at low temperature.
- Theorem 3 (the engine): the gap between the true free energy and its Markov entropy
  decomposition (MED) relaxation obeys the same bound.
- Proposition 1 (the new tool, no locality needed):
  F* - F*_MED <= int pi/sinh^2(pi t) log ||e^{-i b t H}||_{A:C|B} dt,
  where ||X||_{A:C|B} = inf over X = sum L_j R_j (L on AB, R on BC) of sum ||L_j|| ||R_j||.
  Proof: f(z) = Tr(w_B^{z-1} w_AB^{1-z} s^z w_BC^{1-z}) on the strip 0 <= Re z <= 1/2;
  f'(0) is the relaxation gap; Hirschman's three-line bound with |f| <= 1 on Re z = 1/2.
- Proposition 2: a Lieb-Robinson bound in the ordered norm (Haah-Hastings-Kothari-Low
  factorization, one factor of G per Dyson path).

## Bearing on the crux (ARGUED)

- Our Euclidean lattice measure is classical with finite range, so it is an exact Markov
  field: CMI = 0 and MED is exact. The theorem is empty there.
- In the transfer-matrix form, the 4D torus of time extent L_t is a quantum Gibbs state at
  inverse temperature L_t. The decay length bound grows linearly in L_t, so it says nothing
  in the ground-state limit, where the gap lives.
- The inputs are real-time Lieb-Robinson locality only. These hold for gapless systems too
  (the author cites the critical chain, decay length ~ b). So the method cannot separate
  gapped from gapless, the same wall as MA63 (row 2487): true for the free massless field.
- What it does teach: a free-energy gluing defect (F* - F*_MED) is the derivative at z = 0 of
  an analytic function on a strip, so it is bounded by boundary data through Hirschman's
  formula. Our doubling defect Phi_2 is also a free-energy gluing defect. A transfer would
  need a boundary bound on the far edge that carries gap-strength information (decay of the
  ordered norm in the time direction, not only in space). We have no such input; that is
  the crux again, in the form "decay of real-time factorization error uniformly in t".

## Verdict

No move. Endpoints unchanged. Kept as a tool: Proposition 1 (strip interpolation for a
free-energy relaxation gap).
