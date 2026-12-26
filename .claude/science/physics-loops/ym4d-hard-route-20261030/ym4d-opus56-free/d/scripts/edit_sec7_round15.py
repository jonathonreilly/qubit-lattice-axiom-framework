# round 15: log entry for referee M, cross references of auditor K. Run once.
import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
f=os.path.join(base,'sec7.md')
s=open(f).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80])
    s=s.replace(old,new)
rep("is not a theorem of the release (see Section 5.4, item 1).","is not a theorem of the release.")
rep("what is needed is a calendar with the right periods, and that is the lemma in Section 5.4, item 1.)","what is needed is a calendar with the right periods, and that is Lemma B.0 in Appendix B.)")
assert 'Referee M' not in s
s=s.rstrip('\n')+'''

*Referee M* (files in `work/refM/`; a fresh subagent, who fixed his verdict before he read this section and did not open the folders of the earlier referees), read Sections 1, 2 and 5 as they stood in round 13. Verdict: no failing step in Proposition 5, Theorem 7, Corollary 7.1, Lemmas 7.2 and 7.3 and Steps 1 to 6, after three passes line by line. He looked in particular at the order of the constants K_3, C_4, K_2 in Lemma 7.3, at A_1 Z* om_1 = 4 + o(1), at the uniformity in d, and at losses e^{O(L)} against e^{-L^2/16}. For U(1) the first step that fails is Step 2 (b), as the text says. His points, all accepted:
1. The status of the cube data was overstated. The audit in round 8 covered Lemma 1094 for ordinary boxes only. The draft has twisted boxes only for SU(n) (l. 37114), it says itself that equivariance of the rules at fixed seeds is not assumed (l. 37244), and zeta as a local function of (U, xi) was my own addition. All of this is now proved in Appendix B.
2. The table in Section 0 said "for ALL base sizes"; Corollary 7.1 proves base sides >= 8s.
3. Section 9 said that the proofs of the release are not needed any more. The remark on the least period contradicts this.
4. Two citations of the release (`Bar.exists_above` states only that some admissible value exists above any b, and the rest is the monotonicity of the conditions; the theorem with the quantifiers in its statement is `himalayasV`).
His tests: the identity det(H off ran t) det(L_0)^2 = det(t* t) det(Q_V) in 13 cases with three kinds of W, to 1.2e-12; (5.5) in 27 cases on sides 2, 3, 4 with random phases, to 5e-12; Lemma 7.2 exactly on 272 113 random chains, no violation, worst ratio 1.000; the sums in Step 2 (a) on sides 4 to 24 (differences below 7e-4 for a scalar W(0), constants up to 0.14 for a non-scalar one); lowest eigenvalue of H off ran t 0.141, 0.027, 0.0083 on 2^4, 3^4, 4^4; Phi_G(4n') again; the variance inequality for Gaussian measures (smallest ratio 1.48); and by hand Z* = pi^{-6} (pi/(2 beta))^{9/2} on the one-site twisted box, equal to (5.3).
Not checked by him: that cube data exist for d > 1 (he read only parts of the draft), the Lean release (not compiled), no Monte Carlo, Sections 3, 4, 6 and Appendix A.
'''
open(f,'w').write(s)
print('ok',len(s))
