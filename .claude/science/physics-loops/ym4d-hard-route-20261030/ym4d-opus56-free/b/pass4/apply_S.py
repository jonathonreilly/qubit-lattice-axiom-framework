# one-time edits that bring in section 12 (Theorem S) and renumber the referee log; starts from before_S/
import re
def load(f): return open('before_S/'+f).read()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:100]); return s.replace(a,b)
# ---- section 0
s=load('s00.md')
s=rep(s,"the version at fixed small physical size is claimed in row 2453 (unchecked); the plan is in row 737","the version at fixed small physical size (no flux along the long circle) is in row 2453, see 12; the plan is in row 737")
s=rep(s,"| 2-4 | Theorems N and D.","""| 12 | Theorem S. SU(n) on R^2 x T^2 with a 't Hooft twist through a thin torus of small **fixed physical** size: a gap in every sector of electric flux and a string tension bounded below, both **uniform in the cutoff** | PROVED GIVEN the November 2026 construction and the statements of row 2453 listed in 12.2 (I read their proofs and found no failing step; nobody else has checked them) | the gap without flux along the long circle, uniform in the cutoff: row 2453; a tension at fixed lattice size: Misumi; the physical picture: Tanizaki and Unsal, arXiv:2201.06166 | the lower bound on the tension (a vortex weight that does not depend on the cutoff); the gap in the sectors with flux |
| 2-4 | Theorems N and D.""")
s=rep(s,"critic141.md sections 1, 2; the last step of row 2453 | - | - | they hold; one bound in critic142.md is not proved by its text |",
 "critic141.md sections 1, 2; row 2453, the chain that leads to (2396), (2406) and to sections 713-724 | - | - | they hold, or no failing step was found; one bound in critic142.md is not proved by its text |")
s=rep(s,"Section 12 is the referee history.","Section 13 is the referee history.")
s=rep(s,"sections 8 to 11 also ym4d-fresh-attack-astra63/build.md sections 631-634 and 653-672 (read; only the steps named in section 11 checked),","sections 8 to 12 also ym4d-fresh-attack-astra63/build.md (row 2453; the sections listed in section 11, item 5),")
open('s00.md','w').write(s)
# ---- section 11, item 5
s=load('s11.md')
a=s.index("5. **Row 2453, the step from (2396)"); b=s.index("6. **Row 2453, sections 665-672")
new='''5. **Row 2453 (ym4d-fresh-attack-astra63/build.md), the gap on R^2 x T^2 at fixed small physical size, (2406). No failing step found.** The last step, from the one-box input (2396) to Theorem 1130, holds: it is Lemmas W1 and W2 with a gradual lengthening in place of the doubling.
   For the input itself I read, line by line, sections 61-67 (one-step decoupling, imports from the November release), 74-80 and 127-130 (locality, transfer between boxes), 609-630 (the weak box), 631-664 (likelihood of the whole refinement, twisted boxes, the gap) and 713-724 (local estimates on boxes of polynomial
   size). By hand I checked, among others: the affinity bound (2293), Lemma 1085, the powers of the volume and of the coupling in (2353)-(2361), the kernel in (2370), the label count in (2320), the convexity bounds (541) and Theorem 212, the folding identity (2597). The idea is that the log likelihood of the whole
   refinement against an explicit coarse law is a sum of local terms, that it is almost constant on one reference cube, and that this passes to other boxes, twisted ones included, by local comparison.
   *Not followed:* the selection of the family through the Lean files (sections 74, 613, 637), Lemmas 202 and 203, the end of Theorem 201, and the public construction itself (I compared some definitions in its Lean source with the text, and ran no Lean check). This is one reading by one reader; no step was recomputed by machine.
   It deserves an independent check from the bottom up, since section 12 rests on it.
'''
s=s[:a]+new+s[b:]
open('s11.md','w').write(s)
# ---- referee log
s=load('s12.md'); s=rep(s,"## 12. Referee log","## 13. Referee log"); open('s12.md','w').write(s)
# ---- section 8 (through the build script)
s=load('build_s08.py')
tail="open('s08.md','w').write("
extra='''rep('what each referee saw is recorded in section 12.','what each referee saw is recorded in section 13.')
rep('(labelled PROVED there; I found no check): the trace G_+ below','(labelled PROVED there; no check on file; I read the chain, see section 11): the trace G_+ below')
rep('I checked only the step from (2396) to the gap (section 11).\\nEven with it the result is R^2 x T^2 with a small torus. W4 says nothing uniform about the tension, and letting','I read its proof and found no failing step (section 11).\\nEven with it the result is R^2 x T^2 with a small torus. W4 says nothing uniform about the tension; section 12 does, given that input and a vortex weight. Letting')
rep('is of order one is again the crux ((AC\\') of row 669).','is of order one is again the crux ((AC\\') of row 669).')
'''
assert s.count(tail)==1
s=s.replace(tail,extra+tail); open('build_s08.py','w').write(s)
# ---- assemble
s=load('assemble.py')
s=rep(s,"Referee history in section 12. A better trace","Referee history in section 13. A better trace")
s=rep(s,"+open('s11.md').read()+'\\n'+open('s12.md').read()","+open('s11.md').read()+'\\n'+''.join(open('../pass5/secS_%d.md'%i).read() for i in (1,2,3))+'\\n\\n'+open('s12.md').read()")
open('assemble.py','w').write(s)
