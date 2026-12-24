import os,sys
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def edit(name,pairs):
    p=os.path.join(base,name); s=open(p).read()
    for a,b in pairs:
        if s.count(a)!=1:
            print(name,'count',s.count(a),a[:80]); sys.exit(1)
        s=s.replace(a,b)
    return p,s
out=[]
out.append(edit('sec0.md',[
("""The scheme and several steps are due to the same draft; what is new is a complete proof in one place, shorter, for SU(2) |
""","""The scheme and several steps are due to the same draft; what is new is a complete proof in one place, shorter, for SU(2) |
| Corollary 8.2 | A continuum limit with a mass gap for SU(2) on R^2 x T^2_{2s} with twist, for small s: along a subsequence of cutoffs the lattice theories converge to a theory with a Hilbert space, a Hamiltonian H >= 0, a unique vacuum, no spectrum in (0, log(50/13)/(8s)), and some spectrum above | PROVED in Appendix B, Section B.11, from the same two inputs. This is node T4 of Route T for small s, in the sense of subsequences; uniqueness of the limit is OPEN |
"""),
("""Its thin size is small in physical units, and the other two directions stay thin.""",
"""Corollary 8.2 passes to the continuum limit there, along a subsequence. The thin size is small in physical units, and the other two directions stay thin."""),
]))
out.append(edit('sec5.md',[
("""The crux is not touched. Existence of a continuum limit is not claimed either: on a fixed box the laws Q for a sequence of refinements have limit points by compactness, every limit point is close to pi by (5.7), and Proposition 5 (ii) gives the gap for it (ARGUED), but nothing here says that the limit is unique.""",
"""The crux is not touched. For the trajectories of the release a continuum limit with a gap exists along a subsequence (Corollary 8.2 in Section B.11, PROVED from the same two inputs as Theorem 8); that the limit is unique is OPEN, and B.11 says what is missing."""),
]))
out.append(edit('sec9.md',[
("""The constants B_0, B_1 are not computed. The thin side is small in physical units, so this gap says nothing about four large directions.""",
"""The constants B_0, B_1 are not computed. The thin side is small in physical units, so this gap says nothing about four large directions. The continuum limit of Corollary 8.2 is a limit along a subsequence; uniqueness is open (Remark 5 in B.11), and so are rotation invariance and the connection with renormalised local fields."""),
("""(Worth doing besides: an independent check of Appendix B against the Lean source, best of all by a machine.)""",
"""(Worth doing besides: an independent check of Appendix B against the Lean source, best of all by a machine; and uniqueness of the continuum limit in Corollary 8.2, for which a comparison of two periods at the same bare coupling would be enough, Remark 5 in B.11.)"""),
]))
for p,s in out: open(p,'w').write(s)
print('ok')
