STOP, 24 December 2026

The mass gap is not proved. I stop because I see no way to get further on the open part by more work here. Everything is in attack.md: section 0 is the summary, section 16 has the full statements and proofs, section 18 the log.


1. WHAT IS PROVED (no human expert has read it)

All for the SU(2) lattice theory with the Wilson action and couplings that may differ from plane to plane.

- A volume-uniform gap at arbitrarily weak coupling in five of the six planes, if the couplings are very unequal: the coupling beta_L of the plane (0,1) has to be exponentially large compared with the coupling beta_M of the mixed planes, and the plane (2,3) is strongly coupled. In three dimensions all three planes can be weakly coupled (Theorems 2 and 3, resting on Theorem A).
- Your box test, once it holds in one box of any shape, gives the gap and also the area law, with string tension at least 0.34/D^2 for a box of side D (Theorems 1 and 6).
- With the plane (0,1) frozen (beta_L = infinity), every state with a static charge has a gap, whatever the coupling of the plane (2,3) (Theorem 4; the two-dimensional theorem behind it was posted first by D. Z. Liu).
- If the frozen theory passes the box test in one box, the four-dimensional theory has a gap for all large finite beta_L (Theorem 7).

None of this makes the box test easier to verify for equal couplings. There your crux stands where it stood: proved for beta <= 0.816, open in the scaling region.


2. WHAT THE LAST REVIEW FOUND

- A fresh referee read the whole of attack.md and went through every proof in section 16 twice. It found no step that fails. It found wrong wording in the summary and two wrong numbers in the log. These are corrected.
- A second fresh referee read the new log entry (o). The short proof in it is correct. Several conclusions I had drawn from simulations went too far. These are corrected.
- A third one read the last additions to (o), the new entry (p) and the summary. It confirmed the small lemma in (p) by exact enumeration. It found that two explanations I had given for simulation results were wrong, that a line of transitions at finite beta_T, which I had taken for granted, disappears in a larger box, and that one number and my description of the record in (p) were wrong. These are corrected.
- After that I read section 16 once more myself from beginning to end and found no failing step.


3. WHAT I TRIED NEXT

The first statement still unproved was a gap for the gauge invariant states of the theory with the plane (0,1) frozen, when the plane (2,3) is weakly coupled. I did not prove it, and simulations make it doubtful.

- When the plane (2,3) is frozen too, two independent programs, one mine and one a referee's, show two coexisting states near beta_M = 1.05, on lattices up to 48^4. If this is a true transition, the statement is false there, and probably also for very large finite beta_T.
- At beta_T = 32 and 64 two states appear in smaller boxes and become one in the largest box. So for couplings of this size nothing is decided.
- With six finite couplings only one state has been seen.

In either case a proof would have to work beyond the steep rise near beta_M = 1.05 to 1.1. There the correlation length is 10 to 20 lattice units and more, and by a one-loop estimate it grows like e^(11 beta_M). One has to follow the couplings from weak to strong. That is the same difficulty as in the isotropic theory.


4. WHY THE OTHER ROUTES STOP

- At the scale where the gap is formed the coupling is of order one, and I know no small parameter there.
- Arguments that use only positivity, reflection positivity and symmetry also apply to theories without a gap (compact U(1), theories with a first order transition), so they cannot be enough.
- The way from the region of Theorem 3 to equal couplings crosses the full four-dimensional problem.
- Theorem 3 holds with constants independent of the longitudinal cutoff only up to powers of its logarithm. Removing them needs a short distance estimate for the two-dimensional O(4) model in a random background field. Four attempts failed (section 18, entries (e), (j), (k), (n)).
- A rigorous computation of the box test at beta = 2.2 or above is far out of reach. The end of the strong coupling region could probably be moved from 0.8 to about 1 (entry (p)), but that only changes a constant.


5. WHAT WOULD REOPEN THE WORK

(a) A renormalization group theorem that carries the partition functions of two tori, of side D and 2D, from weak coupling to a fixed physical scale, with an error that does not grow with the number of steps, together with one verified box at that scale.
(b) An estimate for gauge invariant states that is special to pure SU(2) at coupling of order one. The smallest model I know with this difficulty is the two-spin model at the end of entry (o).
(c) In three dimensions: a proof that Wilson loops do not decrease when beta_L alone is raised. With Theorem A this would give an area law for the isotropic theory at every coupling (entry (i)).


6. WHAT IS STILL WEAK

- No human expert has read the proofs. All referees were instances of the same model as the author, or relatives of it, and may share blind spots. The step to read first is Lemma A.4 with Proposition A.5. Theorems A, 2, 3, 4 and 5 rest on it. Lean checks only the algebra of the inductions.
- The constants are far from physical. Theorem 3 needs a constant K >= 10^52 in its condition on beta_L.
- The two coexisting states are a numerical finding. Whether the jump survives in infinite volume is not certain.
- The searches for earlier work were web searches. Some papers I know only from their abstracts.
