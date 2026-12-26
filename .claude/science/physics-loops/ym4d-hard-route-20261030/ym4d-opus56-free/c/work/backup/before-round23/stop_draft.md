STOP, 23 December 2026

The mass gap is not proved. I stop because I see no way to get further on the open part by more work here. Everything is in attack.md: section 0 is the summary, section 16 has the full statements and proofs, section 18 the log.


1. WHAT IS PROVED (no human expert has read it)

All for the SU(2) lattice theory with the Wilson action and couplings that may differ from plane to plane.

- A volume-uniform gap at arbitrarily weak coupling in five of the six planes, if the couplings are very unequal: the coupling beta_L of the plane (0,1) has to be exponentially large compared with the coupling beta_M of the mixed planes, and the plane (2,3) is strongly coupled. In three dimensions all three planes can be weakly coupled (Theorems 2 and 3, resting on Theorem A).
- Your box test, once it holds in one box of any shape, gives the gap and also the area law, with string tension at least 0.34/D^2 for a box of side D (Theorems 1 and 6).
- With the plane (0,1) frozen, every state with a static charge has a gap, whatever the coupling of the plane (2,3) (Theorem 4; the two-dimensional theorem behind it was posted first by D. Z. Liu).
- If the frozen theory passes the box test in one box, the four-dimensional theory has a gap for all large finite beta_L (Theorem 7).

None of this makes the box test easier to verify for equal couplings. There your crux stands where it stood: proved for beta <= 0.816, open in the scaling region.


2. WHAT THE LAST REVIEW FOUND

A fresh referee read the whole of attack.md and went through every proof in section 16 twice. It found no step that fails. It found wrong wording in the summary and two wrong numbers in the log; these are corrected.
A second fresh referee read the new log entry (o). The short proof in it is correct. Several conclusions I had drawn from simulations went too far; these are corrected.
A third one read the last additions, the entries (o) and (p) and the summary. @@R21@@


3. WHAT I TRIED NEXT

The first statement still unproved was a gap for the gauge invariant states of the frozen theory when the plane (2,3) is weakly coupled. It seems to be false at some couplings. Two independent simulations, one by me and one by a referee, show two coexisting states near beta_M = 1.05 when the plane (2,3) is frozen too, and near beta_M = 1.1 for beta_T = 16 and 32. This is numerical, on lattices up to 48^4. With six finite couplings I have seen only one state, but my runs do not decide that case.
So a proof would have to work beyond this transition. There the correlation length is more than 20 lattice units and grows like e^(11 beta_M), and one has to follow the couplings from weak to strong. That is the same difficulty as in the isotropic theory.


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

- No human expert has read the proofs. All referees were instances of the same model as the author, or relatives of it, and may share blind spots. The step to read first is Lemma A.4 with Proposition A.5; Theorems A, 2, 3, 4 and 5 rest on it. Lean checks only the algebra of the inductions.
- The constants are far from physical: Theorem 3 needs beta_L >= K (...) with K >= 10^52.
- The two coexisting states are a numerical finding. Whether the jump survives in infinite volume is not certain.
- The searches for earlier work were web searches. Some papers I know only from their abstracts.
