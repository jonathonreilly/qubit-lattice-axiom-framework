s=open('attack.md',encoding='utf-8').read(); t=open('scripts/sec7.txt',encoding='utf-8').read()
for h in ("## 7. The tests","## 8. What is left, and the better question","## 9. Hostile reading of my own text"): assert s.count(h)==1,h
assert "**Theorem 8" not in s
s=s.replace("## 9. Hostile reading of my own text","## 10. Hostile reading of my own text").replace("## 8. What is left, and the better question","## 9. What is left, and the better question").replace("## 7. The tests",t+"\n## 8. The tests")
log="""- [B2] Record checked for the idea of [B1]: drafts/stress.md A.4, remark 2, mentions critical one-component models planted in the Euclidean Wilson measure. There the coupling in time changes, so the kinetic operator (= the
  metric) is not kept. The Hamiltonian version with the metric kept is not on file. Constants computed (scripts/scalar_constants.py): I_3 = 0.4553, 0.389 s <= j_c <= 0.499 s for D = 3.
- [B3] GUIDE test of the inequalities on a ring of 4 sites (scripts/check_scalar_ring.py). First run showed gaps 1.13 at j = 0 and 0.42 at j = 0.15; the exact value at j = 0 is 1.5, so this was an error of the script (lost
  orthogonality in the Lanczos iteration), not of the theorem. Repaired, exact value now asserted in the script; all inequalities hold at 7 couplings.
- [B4] Theorem 8 written with full proof (section 7; tests, open points and hostile reading are now sections 8, 9, 10). Stronger than planned in [B1]: at the critical coupling the infinite-volume vacuum is unique and correlations decay,
  so the missing gap is not a degeneracy of vacua; and static charges are confined.
"""
k=s.index("-"*100); s=s[:k].rstrip("\n")+"\n"+log+"\n"+s[k:]
open('attack.md','w',encoding='utf-8').write(s)
