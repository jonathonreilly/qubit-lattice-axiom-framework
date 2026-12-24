# round 14: referee M's points, Theorem 8 in the other sections. Run once.
import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def read(f): return open(os.path.join(base,f)).read()
def write(f,s): open(os.path.join(base,f),'w').write(s)
def rep(f,old,new):
    s=read(f); assert s.count(old)==1,(f,s.count(old),old[:80]); write(f,s.replace(old,new))

# ---- sec5: rewrite 5.4 items 1 and 2
s=read('sec5.md')
a=s.index("1. *Status of the hypotheses (CITED; audited once, no failing step found).*")
b=s.index("3. *Credit.* Due to the draft:")
new='''1. *Status of the hypotheses.* Theorem 8 in Appendix B: for SU(2) and the lattice theories of OpenAI's November release, cube data exist for EVERY number of refinement steps, with the same constants. Its input is the internal theorem of the release, written out there as Theorem R (CITED: proved in Lean according to its authors; neither I nor a referee ran it), and one remark on its source, which concerns the least period of a calendar.
   So Corollary 7.1 is PROVED given cube data, and for the trajectories of the release it is Corollary 8.1, PROVED from these two inputs.
   The scheme is that of the draft. Its Lemma 1094 (section 631) compares two laws on the whole history (the fields on all levels with their tags): the one that the fine theory produces by blocking, and the one that is drawn from the explicit model at level zero by local reverse rules. The quotient is the exponential of an exact sum S of local terms, and on the periodic cube S is almost constant. The draft claims this for every compact simple group; behind it stand its sections 62 to 67, 77, 129, 611, 621, 625 and 635. In round 8 a fresh subagent went through Lemma 1094 and what stands behind it, for ordinary boxes. No step failed; one estimate was used and stated nowhere.
   Three things that Theorem 7 needs are not in the draft or only in a weaker form: boxes with a twist (only for SU(n), and only in law), rules that commute with central gauge transformations, and the seeds zeta as local functions of (U, xi). Up to round 13 this file cited the draft for all of them, which was too much. Appendix B proves everything that is needed and does not use the draft's proofs.
2. *Central gauge transformations* are used in the lift to Lam^ in Step 3 and in Step 5. The draft has the invariance of the reverse description only in law and repairs this by a coupling on the cover (Lemmas 1126, 1127). In Appendix B the rules themselves are chosen equivariant, part (d) of the proof of Theorem 8. Then (S1) holds as stated, and the lift is immediate.
'''
s=s[:a]+new+s[b:]
write('sec5.md',s)

# ---- sec0
rep('sec0.md',"| At one fixed (small) physical size: a gap on R^2 x T^2_s with twist, with constants that do not depend on the cutoff, for ALL base sizes. The input (\"cube data\")",
"| At one fixed (small) physical size: a gap on R^2 x T^2_{2s} with twist, with constants that do not depend on the cutoff, for all base sides >= 8s. The input (\"cube data\")")
rep('sec0.md'," That the public construction delivers the cube data is claimed in that draft and is CITED here; an audit of that part found no failing step. See Section 5.4 |",
''' See Section 5.4 |
| Theorem 8, Corollary 8.1 | The public construction delivers the cube data: for SU(2) and the lattice theories of OpenAI's November release, for EVERY number of refinement steps, with the same constants. So along its trajectories the gap of Corollary 7.1 holds for ALL cutoffs | PROVED in Appendix B from two inputs: the internal theorem of the release (Theorem R there, CITED: it is in Lean, which I did not run) and one remark on its source (the least period of a calendar). The scheme and several steps are due to the same draft; what is new is a complete proof in one place, shorter, for SU(2) |''')
rep('sec0.md',"Corollary 7.1 passes in the two large directions, given the cube data; its thin size is small in physical units.",
"Corollary 8.1 passes in the two large directions, given the theorem of the release: one fixed physical size, all cutoffs, constants free of the cutoff. Its thin size is small in physical units, and the other two directions stay thin.")
rep('sec0.md',"and Theorem 7 replaces that inequality by an exact local identity and one estimate on one small periodic cube, an ultraviolet input without twist and without a long direction.",
"Theorem 7 replaces that inequality by an exact local identity and one estimate on one small periodic cube, an ultraviolet input without twist and without a long direction, and Theorem 8 proves this input from the public construction.")
rep('sec0.md',"Appendix A proves the two-dimensional input.","Appendix A proves the two-dimensional input of Theorems 3, 4 and 6, Appendix B the input of Theorem 7.")

# ---- sec8
rep('sec8.md',"Theorem 7 is the way around this: it needs one cube of a fixed size only.","Theorems 7 and 8 are the way around this: one cube of a fixed size is enough.")
rep('sec8.md',"Theorem 7 shows that such an analysis on one small periodic cube is enough.","Theorem 7 shows that such an analysis on one small periodic cube is enough, and Appendix B takes it from the public construction.")

# ---- sec9
s=read('sec9.md')
a=s.index("6. **Theorem 7 is an implication.**"); b=s.index("7. **Neutral observables on the face**")
s=s[:a]+'''6. **Theorems 7 and 8.** Theorem 7 is an implication, and Theorem 8 provides its hypotheses from Theorem R, which I transcribed by reading the Lean source of the release. No machine checks this transcription, and the release itself was not compiled here. That the least period in the list of requests can be 0 is read off from the source and is not part of a statement of the release. The constants B_0, B_1 are not computed. The thin side is small in physical units, so this gap says nothing about four large directions.
'''+s[b:]
a=s.index("- The cube data of Section 5.2 for the public construction."); b=s.index("- A bound for the charge density of the sheets")
s=s[:a]+'''- Node T5 of Route T, the way from small s to all s. With Corollary 8.1 the ultraviolet part of the route is done for small s, given the release. What is left is the crux again, in the form of Section 5.4, item 6. (Worth doing besides: an independent check of Appendix B against the Lean source, best of all by a machine.)
'''+s[b:]
write('sec9.md',s)
print('ok')
