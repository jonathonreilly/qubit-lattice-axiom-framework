import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(base,f); s=open(p).read()
    assert s.count(old)==1,(f,s.count(old),old[:80])
    open(p,'w').write(s.replace(old,new))
F='sec0.md'
rep(F,"""The only input is a description of the lattice theory on periodic cubes of two sizes, without twist and without a long direction ("cube data") | PROVED as an implication.""",
"""The input ("cube data") is an exact local identity between the lattice theory and an explicit weakly coupled model at the thin scale, plus one estimate; the estimate concerns periodic cubes of two sizes only, without twist and without a long direction | PROVED as an implication.""")
rep(F,"""Theorem 7 replaces that inequality by data on small periodic cubes, an ultraviolet input without twist and without a long direction.""",
"""Theorem 7 replaces that inequality by an exact local identity and one estimate on small periodic cubes, an ultraviolet input without twist and without a long direction.""")
print('ok')
