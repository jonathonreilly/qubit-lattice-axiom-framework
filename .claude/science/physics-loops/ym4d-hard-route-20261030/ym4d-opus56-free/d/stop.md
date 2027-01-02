STOP, 23 December 2026

The Yang-Mills mass gap is NOT proved here. Your crux (Phi <= 1/100 at one physical size,
isotropic coupling, beta -> infinity) is where it was. I stop because I judge that more work
of this kind will not move it, not because the problem is solved.

WHY MORE WORK HERE WILL NOT GET FURTHER ON THE GAP

Every gap that is proved in attack.md comes from a box that is under control because the coupling
is weak (a thin torus with a twist) or because the lattice is effectively at strong coupling (the
sheets). The isotropic theory at a fixed physical size has a coupling of order one, and I have no
tool that works there. The lines in Section 8 that aimed at the gap itself fail in one of three ways:
 - they would work for weakly coupled U(1) or for other massless theories as well;
 - they need, as an input, control at a coupling of order one, which is the crux again;
 - they lose powers of the cutoff.
The weakest form of the crux that I know is any upper bound exp(c beta) for the correlation length
of the lattice theory with c inside the tolerance of Theorem T. I have no idea how to prove it.

WHAT IS PROVED (attack.md, Section 0, has the exact statements and the status of each)

Elementary, complete in the file:
 - the doubling criterion for boxes of any shape (Theorem 1);
 - the gap on the thin twisted torus for all base sizes at very large beta (Theorem 2);
 - gaps for the anisotropic theory near one infinite plaquette coupling, d = 3 and 4
   (Theorems 3, 4, Appendix A), and decay of the charged correlations there (Theorem 6).
Given the internal theorem of OpenAI's November release (cited, not recompiled) and a few facts
that I read off from its source (label READ OFF):
 - at one fixed small physical size, for all cutoffs, a gap on R^2 x (thin torus with twist), its
   continuum limit, the size of the gap, and uniqueness of the limit of the blocked fields
   (Theorems 7 to 9, Corollaries 8.1 to 8.4 and 9.1);
 - limits of the local fields along subsequences, and the two-point function of tr F^2
   (Theorems 10, 11);
 - for the isotropic SU(2) theory on the trajectories of the release, in every volume whose sides are
   multiples of s, an UPPER bound for the gap: the correlation length is at least
   exp((3 pi^2/11 - o(1)) beta) (Theorem 12). This is the easy half and holds for massless
   theories too. With it, your bound for Phi, if somebody proves it on these trajectories, gives one
   continuum limit of the blocked fields on R^4 with one vacuum and a gap that is positive and finite.

STATE OF THE REVIEW

The whole file was read by a fresh hostile referee (W), later changes by two more (X, Y). Y found no
failing step in Theorem 12, Corollary 12.1 or Corollary 9.3. The first statement that did not hold
was an estimate in (F36), marked ARGUED, on which nothing depends. It is corrected, and so are the
overclaims that he listed. The repairs after his report were read again only by me.

ON TRUST

 - The theorem of the release, my transcription of it (Appendix B.1), and the READ OFF items.
 - Nothing was compiled in Lean. All referees are language models of the same family as the author.

WHAT COULD STILL BE DONE (none of it bears on the gap at large size)

 - One sequence of couplings for all small thin tori. In the file every pair (B,s) has its own. I
   looked at this again in the last round and did not finish it.
 - Uniqueness of the local fields (F35); a string tension on the thin torus (F34); a rate for the
   convergence in the cutoff (F36).
 - A bound for the charge density of the sheets (F29), the only one of these that would give a new
   gap: for the sheets, in the continuum limit of two of the four directions.
 - Most useful of all: an independent check of Appendix B.1 against the Lean source, by a machine.
