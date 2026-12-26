# Updates log18.md for version 4 (Theorem B / Theorem 4). Run once from work/.
import io
p='log18.md'
s=io.open(p,encoding='utf-8').read().rstrip('\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)
i=s.index("- **Can the twist estimate of Appendix A be carried to four dimensions? FAILED (ARGUED).**")
j=s.index("- **Double face: CORRECTION of an earlier version of this log.**")
s=s[:i]+"""- **Can the twist estimate of Appendix A be carried to four dimensions? HALF of it, on the face.** On the face beta_L = infinity the transverse plaquettes are invariant under rotations that depend on the longitudinal position, so the estimate holds there for every beta_T. The consequence for charged states is now a theorem (Theorem 4, Appendix B). What still stops:
  (i) neutral quantities need a substitute for Lemma A.2, and SU(2) plaquettes have no ferromagnetic representation (write a link in the basis 1, i, j, k: a plaquette is a sum of 64 terms, and no choice of signs makes them all positive, since the value 4 would be reached), so correlation inequalities of this kind are not available;
  (ii) for finite beta_L the pure-gauge directions are covariant derivatives, which depend on the fluctuating field, and the identity behind the estimate is lost beyond the length sqrt(beta_L).
"""+s[j:]
rep("This would be a starting point with all six couplings large. What is missing for a proof is the neutral sector, see the entry above.",
"This would be a starting point with all six couplings large. The charged half of this is a theorem (Theorem 4). What is missing for a proof is the neutral half, see the entry above.")
rep("All 28 points are taken into the present text.","All 28 points are taken into the present text (for Appendix B see the end of this section).")
k=s.index("- **Static charges at every beta_T (work/anchor3/r1.md")
s=s[:k]+io.open('log_v4_entry.md',encoding='utf-8').read().rstrip('\n')+"\n"
io.open(p,'w',encoding='utf-8').write(s)
print(len(s))
