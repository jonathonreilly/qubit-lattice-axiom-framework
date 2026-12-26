import io
P='work/new/'
def rd(f): return io.open(P+f,encoding='utf-8').read()
def wr(f,s): io.open(P+f,'w',encoding='utf-8').write(s)
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110])
    return s.replace(a,b)

# ================= Section 0
s=rd('sec0.md')
s=sub(s,"CITED (external or from ./record, not rechecked by me), PROVED FROM CITED THEOREM R (complete argument here, given that theorem and the remark on its source in Appendix B), ARGUED",
"CITED (external or from ./record, not rechecked by me), READ OFF (taken from the general lemmas or from the proofs of a cited source, for a case that its final theorem does not state; weaker than CITED), PROVED FROM CITED THEOREM R (complete argument here, given that theorem and the remark on its source in Appendix B; further inputs are named), ARGUED")
s=sub(s,"Two kinds of seeds can be proved: a thin torus with a centre twist (Theorem 2),\nand a stack of two-dimensional sheets,",
"Two kinds of seeds can be proved: a thin torus with a centre twist (Theorem 2 at very large beta; Theorems 7 and 8, given the public construction, at one fixed small physical size for all cutoffs),\nand a stack of two-dimensional sheets,")
s=sub(s,"The step that is missing is the way from a seed to the isotropic theory at a fixed physical size.",
"The step that is missing is the way from a seed to the isotropic theory in four large directions, at a fixed physical size.")
s=sub(s,"with the centre twist in the thin plane: for beta >= C n^44 the flip-even gap","with the centre twist in the thin plane: for beta >= C(eta) n^44 the flip-even gap")
s=sub(s,"for all two-dimensional nearest-neighbour spin models with such a symmetry and all boundary conditions (for the O(N) models mostly known;",
"for all two-dimensional nearest-neighbour spin models with such a symmetry whose weights are smooth, with bounded logarithmic derivatives up to order 4, and for all boundary conditions (for the O(N) models mostly known;")
s=sub(s,"| Theorem 8, Corollary 8.1 | The public construction delivers the cube data: for SU(2) and the lattice theories of OpenAI's November release, for EVERY number of refinement steps, with the same constants. So along its trajectories the gap of Corollary 7.1 holds for ALL cutoffs | PROVED in Appendix B from two inputs: the internal theorem of the release (Theorem R there, CITED: it is in Lean, which I did not run) and one remark on its source (the least period of a calendar).",
"| Theorem 8, Corollary 8.1 | The public construction delivers the cube data: for SU(2) and lattice theories to which the internal theorem of OpenAI's November release applies (for calendars with the periods of Lemma B.0, not those of its final theorem), for all large B, for every s that is a power of two between two fixed powers of log B, and for EVERY number of refinement steps, with the same constants. So along these trajectories the gap of Corollary 7.1 holds for ALL cutoffs | PROVED in Appendix B from two inputs: the internal theorem of the release (Theorem R there, CITED: it is in Lean, which I did not run; my transcription contains the conditions on a calendar, (P1) to (P6)) and one remark on its source (the least period of a calendar, READ OFF).")
s=sub(s,"for the whole sequence of cutoffs also (CONV), see Theorem 9. This is node T4 of Route T for small s, for the blocked fields; for the renormalised local fields see Theorem 10 |",
"for the whole sequence of cutoffs also (CONV), see Theorem 9. This is node T4 of Route T for small s, for the blocked fields and for each pair (B,s) separately: every s has its own sequence of couplings, while T4 has one sequence for all small s. For the renormalised local fields see Theorem 10 |")
s=sub(s,"if Phi <= 1/100 - eps along some sequence of cutoffs, then the gap holds for ALL large cutoffs | PROVED FROM CITED THEOREM R, the remark on the least period and (CONV), the convergence on the small cube (Section B.12). The release states (CONV) for its own calendars; for the periods used here I read it off its proof. It gives no bound for Phi |",
"if Phi <= 1/100 - eps along some sequence of cutoffs, then the gap holds for ALL large cutoffs | PROVED FROM CITED THEOREM R, the remark on the least period and (CONV), the convergence on the small cube (Section B.12). The release states (CONV) for its own calendars; for the periods used here it is READ OFF. The number 1/100 uses your doubling step Phi(2D) <= 70 Phi(D)^2, checked in Lean in the record; with Theorem 1 alone it is 1/1000. No bound for Phi is given |")
s=sub(s,"This is node N4 (T4) of the record for small s, with the renormalised fields and the trajectories of the release in place of those named there |",
"This is node N4 (T4) of the record for small s, for each pair (B,s) separately, with the renormalised fields and the trajectories of the release in place of those named there |")
s=sub(s,"(FB), the bounds of the release on periodic cubes (Section B.13). The release states (FB) for its own calendars; for the periods used here I read it off its proof.",
"(FB), the bounds of the release on periodic cubes (Section B.13). The release states (FB) for its own calendars; for the periods used here it is READ OFF.")
s=sub(s,"| Theorem 11 | The two-point function of tr F^2 on the thin twisted torus, for separations between s and Ks along a direction of the base: uniformly in the cutoff it is a constant times that of three free gluons whose momenta are shifted by the twist, up to a factor that tends to 1 for B -> infinity. (The constant is the normalisation of the field. It does not depend on the distance; it may depend on the cutoff, within fixed bounds.)",
"| Theorem 11 | The connected two-point function of tr F^2 on the thin twisted torus, for separations between s and Ks along a direction of the base: uniformly in the cutoff it is a constant times that of three free gluons whose momenta are shifted by the twist, up to a factor that tends to 1 for B -> infinity. (The constant is the normalisation of the field. It is explicit and depends only on B, not on the cutoff.)")
s=sub(s,"given the field at level zero (Section B.14). It is needed for calendars that start at stage 7, which the general lemmas of the release allow but its final theorem does not use |",
"given the field at level zero (Section B.14). All of them are needed for calendars that start at stage 7, which the general lemmas of the release allow but its final theorem does not use: READ OFF |")
s=sub(s,"a doubling step for the neutral sector alone, for every coupling, and with it the neutral gap",
"a doubling step for the neutral sector alone, at every coupling where one box has Phi_+ <= 1/50, and with it the neutral gap")
# tests
s=sub(s,"Theorem 3 passes in the two longitudinal directions only, and only through Corollary 3.2, which uses a long unrefereed paper; the transverse lattice stays.",
"Theorem 3 passes in the two longitudinal directions only, and only through Corollary 3.2, which uses a long unrefereed paper; there beta_34 has to stay in an interval that shrinks with the cutoff, 0 <= beta_34 <= 1/(550 n_N^2) with n_N proportional to the inverse longitudinal spacing, and the transverse lattice stays.")
s=sub(s,"Corollaries 8.2 to 8.4 pass to the continuum limit there, and by Corollary 9.1 the limit exists without passing to a subsequence.",
"Corollaries 8.2 to 8.4 pass to the continuum limit there, and by Corollary 9.1, which needs (CONV) too, the limit exists without passing to a subsequence.")
s=sub(s,"the gap holds for all large cutoffs (Corollary 9.2). How to get the bound is as open as before.",
"the gap holds for all large cutoffs (Corollary 9.2; for the bound 1/100 it uses your doubling step). How to get the bound is as open as before.")
wr('sec0.md',s)

# ================= Section 5
s=rd('sec5.md')
s=sub(s,"The lower bound is uniform in the cutoff and in the base (Corollary 7.6 (a)).",
"The lower bound is uniform in the cutoff and in the base, for base sides >= 4sm (Corollary 7.6 (a)).")
s=sub(s,"(CITED: proved in Lean according to its authors; neither I nor a referee ran it), and one remark on its source, which concerns the least period of a calendar.",
"(CITED: proved in Lean according to its authors; neither I nor a referee ran it), and one remark on its source, which concerns the least period of a calendar (READ OFF). The calendars are those of Lemma B.0.")
wr('sec5.md',s)

# ================= Section 7 (stale sentence)
s=rd('sec7.md')
s=sub(s,"(Later I read the statement once more. It is universal in B and in the calendar, so nothing has to be run again; what is needed is a calendar with the right periods, and that is Lemma B.0 in Appendix B.)",
"(Later I read the statement once more. It is universal in B and in the calendar. So no part of the release has to be proved again; what is needed is a calendar with the right periods that satisfies the requests. This is Lemma B.0 in Appendix B, which has a written proof there since round 24.)")
wr('sec7.md',s)

# ================= Section 9
s=rd('sec9.md')
s=sub(s,"Theorem 7 is an implication, and Theorem 8 provides its hypotheses from Theorem R, which I transcribed by reading the Lean source of the release. No machine checks this transcription, and the release itself was not compiled here. That the least period in the list of requests can be 0 is read off from the source and is not part of a statement of the release.",
"Theorem 7 is an implication, and Theorem 8 provides its hypotheses from Theorem R, which I transcribed by reading the Lean source of the release, together with the conditions (P1) to (P6) on a calendar. No machine checks this transcription, and the release itself was not compiled here. The calendars used here are those of Lemma B.0; its proof is written out in B.1. That the least period in the list of requests can be 0 is READ OFF from the source and is not part of a statement of the release.")
s=sub(s,"the release states it for its own calendars, and for the ones used here I read it off the proof. Theorem 10 on the renormalised local fields",
"the release states it for its own calendars, and for the ones used here it is READ OFF. Theorem 10 on the renormalised local fields")
s=sub(s,"like (CONV) the release states them for its own calendars, and for the ones used here I read them off the proof. Theorem 10 gives limits along subsequences only.",
"like (CONV) the release states them for its own calendars, and for the ones used here they are READ OFF. Theorem 10 gives limits along subsequences only.")
s=sub(s,"Theorem 11 on the two-point function of tr F^2 (for separations along a base direction, and up to a normalisation constant) uses (INS), the exact formula for insertions at level zero. This is the longest single piece of transcription in this file, and it relies on the general lemmas of the release for calendars that start at stage 7, which its final theorem does not use.",
"Theorem 11 on the two-point function of tr F^2 (for separations along a base direction) uses (INS), the exact formula for insertions at level zero, and the normalisation of the rows in (R2). (INS) is the longest single piece of transcription in this file, and it is READ OFF: it relies on the general lemmas of the release for calendars that start at stage 7, which its final theorem does not use.")
s=sub(s,"The textbook facts (Ginibre, Griffiths, Fortuin-Kasteleyn-Ginibre, Jentzsch, min-max) are used as known.",
"The textbook facts (Ginibre, Griffiths, Fortuin-Kasteleyn-Ginibre, Jentzsch, min-max, the chessboard estimate, Hoelder's inequality for traces, Poisson summation) are used as known.")
s=sub(s,"(A side question, see (F35): whether the limits of the local fields are unique.) What is left for large s is the crux again, in the form of Section 5.4, item 6.",
"(Side questions: whether the limits of the local fields are unique, see (F35); and a string tension on the thin torus, which (F34) reduces to one bound for the quotient of two twisted partition functions.) Route T also has ONE sequence of couplings for all small s, while here every pair (B,s) has its own; this is a second thing that is missing. What is left for large s is the crux again, in the form of Section 5.4, item 6.")
wr('sec9.md',s)
print('ok')
