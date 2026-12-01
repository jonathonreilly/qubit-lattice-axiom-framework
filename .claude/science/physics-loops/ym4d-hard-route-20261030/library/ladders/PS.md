# Ladder PS: planar stability of the master-field equation (the order-one crossing)

Target (row 1708 section 7): at one order-one beta, a master field W_beta exists and the linearised planar Schwinger-Dyson operator has a bounded inverse in the norm sup_l |delta(l)| e^(-m r(l)) a^(-|l|), with constant kappa.

| Rung | Statement | Status | Row | Gate |
|---|---|---|---|---|
| PS1 | Exact specification of a Newton-Kantorovich certificate (finite loop set, exact arithmetic, inequalities) whose pass proves (PS) at one beta | done (unchecked): Theorem C | 1716 | written spec, checked |
| PS2 | Tail lemma closing the truncation (reflection positivity or other) | OPEN in 4D; row-sum form needs 6 beta a^4 < 1; FALSE in the one-plaquette twin weak phase | 1716 | proof by hand, checked |
| PS3 | First exact instance at small beta, matched to the strong-coupling expansion | done (unchecked): twin certificate at beta = 9/10; 4D W(p) = u + 4u^5 | 1716 | exact output |
| PS4 | Certificate at an order-one beta, Lean-checked | open; cost about 1e14 rational operations at Lambda = 16, beyond direct Lean: needs a smarter certificate | | Lean kernel, axioms printed |
| PS7 | Restate (PS) for the weak side (row 1716: as stated it fails in the twin weak phase): smaller perturbation class, other norm, or a modified action without a bulk transition | done: (PS') with centre equation (C); twin both phases; HOLDS by check 1727 | 1722 | done | statement that the twin does not refute |
| PS5 | U(N) twin: the same certificate fails where U(N) is Coulomb (the SU(N) last term is the selective line) | open | | twin comparison as a guide: a proved counterexample rejects exactly the implication it violates; a measurement may suggest a comparison [check 2022 (G1)] |
| PS6 = GPU | Joint rung with ladder LD (row 1717 Lemma I): planar uniqueness in a ball with free boundary; (PS) is its linear infinite-volume form | in progress | 1720 | see LD.md |
| PS8 | (PS'_exact) or quantitative (PS') in 4D | STRONG SIDE PROVED and CHECKED (row 1720, check 1743 HOLDS): unique tracial solution for 0 <= beta <= 19/200, explicit (PS') constants | 1720 | done |
| PS8w | PS8 on the weak branch: uniqueness, or a proved coexistence, or the planar pressure jump | OPEN (row 1744, check 1748 HOLDS): exact weak-side solutions for beta >= 2; continuation from the flat field cannot give uniform uniqueness; test (11) would REFUTE (PS') at that beta (coexistence), zero-leakage open | 1744 | done |
| PS8sel | Selection condition for the planar Gibbs limit among solutions of (P)+(C): Neon row 1765, check 1776 HOLDS, shows (P)+(C) has an exact continuum of solutions on Z^2 for every beta > 1 (only phi = 0 is Gibbs), so uniqueness of (P)+(C) is the wrong target in d >= 2 | queued | 1777 | selection proved in 2D, then 4D weak branch |
| PS9 | Fixed-rank gap: the weak-side connected response where SU(N) and U(N) differ | open | | |
