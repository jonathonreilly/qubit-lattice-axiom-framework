# round 16: log entry for referee N. Run once.
import os
f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new','sec7.md')
s=open(f).read()
assert 'Referee N' not in s
s=s.rstrip('\n')+'''

**Round 10, on Appendix B.**

After referee M's report I wrote out a proof that the public construction delivers the cube data: Appendix B, with Theorem 8 and Corollary 8.1. It replaces the citation of the draft in Section 5.4.

*Referee N* (files in `work/refN/`; a fresh subagent who did not open this section or the earlier referees' files) was asked to find the first step that fails in Appendix B, and to compare Theorem R, (K1) to (K3) and Lemma B.0 clause by clause with the Lean source. Verdict: no failing step; Theorem 8 and Corollary 8.1 follow from the two stated inputs, Theorem R and Z.minLength = 0; no real gap. He found no overclaim in the transcription of the release and confirmed the remark on the least period by following the source himself. His points, all accepted and repaired:
1. The cells of level zero are z + [-1/2,1/2)^4 in the appendix and x + [0,1)^4 in Section 5. I had written that this makes no difference. As it stood, the clause on signs in (S1) was false. His repair, a translation of the fine lattice, is exact and is now in the text.
2. The least period is a property of the proofs in the release and not of its theorem; the text says so now.
3. A quotient e_A may be 0/0 where a tag has probability 0; such histories do not matter.
4. The spanning tree that fixes the signs has to include the end points outside N(A).
5. beta_N = beta^(N) was used and not listed in Theorem R. It is in the source (`Selected.starts`).
6. Erasing clusters may leave new bad points that are not flags; this is harmless.
7. Constants and units: C_0 + 1 in (K3), a distance 2 in place of 1 in the definition of the marks, a factor ka^C, the units of r_1.
His tests: the exchange argument (B.4) by exact enumeration on 3800 random chains with pins and marks (no violation, largest quotient of the two sides 0.98); Lemma B.5 on 60 chains with hard walls (decay 0.40 to 2.38 per site against the 0.011 to 0.092 of the lemma, so a weak test); the construction in Lemma B.7 in four dimensions for ro = 3 to 8 (C_3 between 10 and 64, often growing by a factor 1.4 to 2 between ro = 4 and 8, so these sizes do not confirm that it is bounded; the proof does); the linearised coercivity in Lemma B.4 in d = 2, 3, 4 (least eigenvalue times l^d between 1.4 and 1.9 for d = 3, 4, independent of the volume); the inequalities between the parameters, which hold for log L >= 801. So B_1 is astronomically large.
Kill test: if b_n did not grow with n, the proof would stop at the bound log |T_n| <= C b_n and at the union bounds that use it.
Not checked by him: Theorem R itself (nothing was compiled), Theorem 7, the draft, and Lemmas B.1, B.6, B.8 by numerical means.
'''
open(f,'w').write(s)
print('ok',len(s))
