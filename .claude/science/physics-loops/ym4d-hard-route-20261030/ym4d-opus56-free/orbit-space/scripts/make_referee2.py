s=open('attack.md',encoding='utf-8').read()
sec=lambda a,b: s[s.index(a):s.index(b)]
two=sec("## 2. Setting","## 3. The curvature term")
six=sec("## 6. The same budget","## 7. The metric alone")
sev=sec("## 7. The metric alone","## 8. The tests")
i=sev.index("**What Theorem 8 says.**"); j=sev.index("**Remark 8.1"); sev=sev[:i]+sev[j:]
sev=sev.replace("## 7. The metric alone cannot force a gap: a gapless Hamiltonian on the same orbit space","## 7. A family of Hamiltonians H_j on SU(2)^E")
k=sev.index("GUIDE (scripts/scalar_constants.py"); sev=sev[:k]
open('for-referee-2.md','w',encoding='utf-8').write("# Text for review (sections 2, 6, 7 of a longer manuscript)\n\n"+two+six+sev)
