# replaces the wrong "double face" paragraph of log18.md by the corrected account; also repairs the heading of section 15 in attack.md
import re,io
p='log18.md'
s=io.open(p,encoding='utf-8').read()
a=s.index("- **Double face. FAILED (ARGUED, one loop).**")
b=s.index("- **Other groups (ARGUED, not written out).**")
new='''- **Double face: CORRECTION of an earlier version of this log.** The model with beta_L = beta_T = infinity and only beta_M finite is symmetric between the two planes. An earlier version of this entry said that it should be massless at large beta_M, and drew a consequence for the route to isotropy. That was wrong, and the consequence is withdrawn.
  The model is a two-dimensional sigma model with target SU(2)^Y / SU(2) and metric beta_M(-Laplacian on Y); its one-loop flow is minus the Ricci curvature. I had looked only at the curvature of the starting metric (`tools/double_face_ricci.py`): it is negative for smooth transverse modes (Ric / |grad f|^2 = +0.06, -0.05, -0.16, -0.28 for the lowest mode on transverse tori of side 4, 8, 16, 32), so their stiffness grows at first.
  But the metric changes along the flow. Integrating the flow (`tools/double_face_flow.py`) shows that the growth is transient (at most 26 per cent for side 16) and that all stiffnesses vanish together, at log(scale) = 10.6, 11.1, 11.1, 11.1 times beta_M for transverse sides 2, 4, 8, 16. So at one loop the model has a gap of order e^(-11.1 beta_M) at every beta_M, hardly depending on the transverse size (ARGUED, one loop).
  This would be a starting point with all six couplings large. What is missing for a proof is the neutral sector, see the entry above.
'''
s=s[:a]+new+s[b:]
io.open(p,'w',encoding='utf-8').write(s)
q='../attack.md'
t=io.open(q,encoding='utf-8').read()
old="## 15. LINE CHOSEN: a mass gap at weak coupling next to the two-dimensional anchor (PLAN; nothing proved yet)"
assert t.count(old)==1
t=t.replace(old,"## 15. LINE CHOSEN: a mass gap at weak coupling next to the two-dimensional anchor (the PLAN, written before the proof; superseded by section 16, which proves more)")
io.open(q,'w',encoding='utf-8').write(t)
