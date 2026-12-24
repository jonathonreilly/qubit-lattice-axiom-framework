# text for a narrow referee: the passages of Appendix C that changed after referee 16
import os
def rd(n): return open('anchor3/'+n,encoding='utf-8').read()
q0,q1,s1=rd('q0.md'),rd('q1.md'),rd('s1.md')
def cut(s,a,b): i=s.index(a); return s[i:s.index(b,i)].strip()
setting=cut(q0,'**Setting.**','**The two-dimensional model.**'); th1=cut(q0,'**Theorem 1 (box criterion).**','**Theorem 2 (the face')
sec1=cut(q1,'**1.1 Transfer operators.**','**1.5 Remark.**')
c0=cut(s1,'**C.0 Statement.**','So one box that passes the test gives'); cons=cut(s1,'**Consequences.** (1)','(2) *The region of Theorem 3.*')
c1=cut(s1,'**C.1 The twist.**','**C.3 Long boxes.**')
c3=cut(s1,'**C.3 Long boxes.**','*Proof.* (a) x_m is the number u'); c4=cut(s1,'**C.4 Proposition (the odd part).**','*Proof.* d = 4; for d = 3')
c5=cut(s1,'**C.5 Lemma (Wilson loop','*Proof.* (a) Fix y and write'); c67=cut(s1,'**C.6 Lemma (one limit state).**','**C.8 Other groups')
r=cut(s1,'*Remark (long transverse sides;','(M\'/M - 1)(g(2M) + S_i(M)).'); i=s1.index('*Remark (long transverse sides;'); rem=s1[i:].strip().replace('; from the referee of version 9','')
t='\n\n'.join(['# Text to be refereed: parts of Appendix C','(Extract. C.3, C.4 and C.5 are quoted without proof; take them as proved. C.8 is left out.)','## Setting',setting,th1,'## Section 1',sec1,'## Appendix C',c0,cons,c1,c3,'(Proof left out.)',c4,'(Proof left out.)',c5,'(Proof left out.)',c67,rem,''])
os.makedirs('referee17/scratch',exist_ok=True); open('referee17/text.md','w',encoding='utf-8').write(t); print(len(t.encode()),t.count('Lean'),t.count('referee'))
