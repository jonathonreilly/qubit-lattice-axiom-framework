# Build ladders for the purity campaign

Owner, 2026-11-28: "Each of these can have its own ladder of work if needed." Earlier the same day: "Build the new math and physics we need to solve the crux - and keep using our LLM bandwidth to do so."

One file per component. Each file holds the target, the rungs in order, and for each rung its status, the row that works it, and its gate. Rules:
- A rung is one statement with quantifiers and constants, small enough for one lane.
- When a lane closes a rung (PROVED and checked by the other provider, or refuted), the lead marks it and queues the next rung at once.
- A lane may split a rung. It records the split in its output; the lead copies it here.
- Every rung that claims to read SU(2) states its matched U(1) twin comparison (crux card, library/gap-purity-crux-card.md section 3). Guide, not a gate: a proved counterexample rejects exactly the implication it violates; a measurement may suggest a comparison [scope per check 2022 (G1); owner rule of 2026-11-29 below].
- A refuted rung is kept, with its counterexample, and the ladder is rerouted, not dropped.

Ladders: LD.md, PS.md, LOOPEQ.md, THM-T.md, LANGEVIN.md, CONT.md (the large-N gap, rows 1708-1753); FLOOR.md (explicit-constant weak step); CARRY.md (A1); RANK.md (candidate A of row 1707); LOCAL.md (candidate B of row 1707, for ExpClusters); LEAN.md (the Lean consumer).


**2026-11-29T01:31:31Z (lead):** after direction rows 1779 (Astra) and 1781 (Neon) agreed, the main attack moved to ladder SU2 (`SU2.md`). Ladders LD, PS, THM-T and large-N LANGEVIN are PARKED as routes to rank two; their results stay on file.


**2026-11-29T07:21:12Z (lead, on Fable row 1818's recommendation):** the twin test for every rung at ORDER-ONE BARE coupling now has a third twin, K7: the SU(2) mixed fundamental-adjoint weight exp(beta_F x + beta_A (4 x^2 - 1)/3) on its first-order line ending near (beta_F, beta_A) = (1.5, 0.9) (row 669, library/gap-skeleton-max-b.md L134; row 708). A volume-uniform statement proved from SU(2), d = 4, reflection positivity, chessboard, pi_1 = 0 and the centre alone was read as unable to give purity near 1 there; the rung must read the weight through numbers. [Scope per check 2022 (G1): this rule FAILS as an admission rule and K7 is a GUIDE (owner rule below); the inference from two phases to purity near 1/2 needs comparable neutral thermal weights at the required time and size, which no row supplies; a qualitative Wilson-specific identity could distinguish the weight as well as a number.]

**2026-11-29T22:56:21Z (owner rule): no recalled or unproved constraints.** The owner asked "do we even need 5D? no recalled or otherwise non-lean constraints - prove the constraints if we are going to rely on them." So:

- The 5D SU(2), K7 and SU(5) twins, and the U(1) twin, are GUIDES from now on, like floats. Their failures rest on numerical evidence (5D, K7, SU(5)) or on a theorem not proved in this repository (U(1): Guth; Fröhlich–Spencer). A guide may flag a step for closer reading. It never accepts or rejects a step, and it never stops a lane.
- A constraint that steers the work counts only when it is proved in the repository, preferably in Lean. That includes method ceilings, "this route cannot work" claims and target values. Two examples of guides: the crossover value 2.2 and the claim that no weak design works below beta about 10. The proved target is only that the two proved edges meet.
- Rows already written keep their twin readings as information. New briefs do not require them.
- Audit of the constraints in use: row 1907.

**2026-11-30T02:52:43Z (row 1915, check 1917): a PROVED false twin.** Theorem TWIN: for every integer q >= 10^280 the 4D SU(2) model with weight exp(J((1+x)/2)^q) (one well, reflection positive, positive characters) has a first-order transition and no seed at its J_t. Unlike the numerical twins, this one may be used as a constraint: a proof of a seed, or of periodic clustering of the conjugate energy locally uniform in coupling, at every coupling, must use a premise which fails for this family, or restrict the claimed couplings or observable. A selected phase, an estimate only along the calibrated sequence, a fixed coupling, or clustering of the half-trace alone escapes it [scope per check 2026 (G2)].
