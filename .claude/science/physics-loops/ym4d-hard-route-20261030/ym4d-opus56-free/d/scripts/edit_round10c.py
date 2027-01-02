import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(base,f); s=open(p).read()
    assert s.count(old)==1,(f,s.count(old),old[:80])
    open(p,'w').write(s.replace(old,new))
rep('sec9.md',"""It would make Theorem 4 uniform in the longitudinal continuum limit at a small fixed ratio e^2/M^2, and so give a gap at one fixed physical size with the 12-plaquettes at weak, not infinitely weak, coupling. The area law of (F30) is a neighbouring question.""",
"""It would make Theorem 4 uniform in the longitudinal continuum limit at a small fixed ratio e^2/M^2, that is, it would pass your second test in two directions; the transverse lattice stays. The area law of (F30) is a neighbouring question.""")
print('ok')
