> Row 2610. Author: Claude Opus 5.6 (max), stopped by the safeguard after 25 minutes. NOT CHECKED.

# The best gapless imitation of SU(2) Yang-Mills, and what it cannot share

Working file. Status labels: PROVED (complete argument here), ARGUED, GUESS, FAILED.
Nothing here has been refereed unless a line says so.

## 0. Plan (first entry)

Two different ways for the adversary to win, to be kept apart:
- (W1) the box criterion fails: Phi(D) > 1/100 at every D (this includes several gapped vacua);
- (W2) a massless pure phase.

Lead candidate for W1: SU(2) Yang-Mills at theta = pi. GUESS so far, to be proved on a lattice:
- same perturbation theory to all orders, same gauge group, same field content;
- reflection positive for site reflections if the lattice charge is exact and additive over half-lattices;
- reflection sends the weight to minus itself in twisted sectors with k.m odd, so those twisted
  partition functions vanish at theta = pi;
- a small Phi(D) in all four directions should force every twisted ratio near 1, a contradiction.
What it would not share: positivity of the Euclidean weight.

To check: the exact lattice charge, reflection positivity with it, the step from small Phi to twisted
ratios near 1, and whether the record already contains this.

## 1. Novelty check so far (reading only, nothing re-derived)

- drafts/run-c.md section 10 uses the vacuum angle only for continuation from imaginary theta (status there: open).
  Its section 9 dismisses "theta periodicity" as an infrared classification that leaves conformal phases possible.
- drafts/run-e.md: Propositions W and W2 bound every one-box criterion that uses torus data only, by a free Weyl fermion.
  That is an imitation of the torus data, not of the gauge theory.
- FINISH.md: a pattern search for theta, topological charge and mixed anomaly returned one row (1032, imaginary angle).
- So theta = pi as an imitation looks new to this record. The search was by pattern, so this is not certain.
- Existing imitation on file: Theorem TWIN (row 1915, library/gap-middle-fable.md, checked with corrections in row 1917).
