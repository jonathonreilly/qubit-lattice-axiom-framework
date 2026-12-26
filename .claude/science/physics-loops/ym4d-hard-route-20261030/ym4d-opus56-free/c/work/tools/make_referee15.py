# Self-contained text for a narrow referee: Section 1 (operators, Lemmas 1.2, 1.3, Theorem 1) and C.1 - C.4 with the new proof of C.4.
import re,io
base='anchor3/'
q0=open(base+'q0.md',encoding='utf-8').read()
q1=open(base+'q1.md',encoding='utf-8').read()
s1=open(base+'s1.md',encoding='utf-8').read()
setting=q0[q0.index('**Setting.**'):q0.index('**Gap.**')].strip()
thm1=q0[q0.index('**Theorem 1 (box criterion).**'):q0.index('**Theorem 2 (the face')].strip()
sec1=q1[q1.index('**1.1 Transfer operators.**'):q1.index('**1.4 Infinite volume.**')].strip()
c=s1[s1.index('**C.1 The twist.**'):s1.index('**C.5 Lemma (Wilson loop')]
# remove the remark on the formal check: the referee shall not rely on it
i=c.index('*Formal check.*'); j=c.index('*Where the errors come from.*')
c=c[:i]+c[j:]
out=['# Free energy of a centre twist from one box test','','## Setting','',setting,'',
     'In Section C, ε(n) is the number of Theorem 1, and C.4 is used for a box n with ε(n) <= 1/100. '
     'With q = 50 ε(n) the exponent is written with σ_{01} = log(1/(50 ε(n)))/(2n_0n_1).','',
     thm1,'','## Section 1','',sec1,'','## Section C','',c.strip(),'']
open('referee15/text.md','w',encoding='utf-8').write('\n'.join(out))
print(len('\n'.join(out).encode('utf-8')))
