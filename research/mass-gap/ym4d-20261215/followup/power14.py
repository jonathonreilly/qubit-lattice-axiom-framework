"""Exact powers in the 18/7 argument. No analytic inputs certified."""
from fractions import Fraction as Q

def audit(e):
    l,r,g=Q(9,7)+e,Q(201,200),-Q(3,7)
    d=r-l
    assert 2-512*(r-1)<0
    assert 6*Q(9,8)/7 < r < 11*Q(9,7)/12
    other=[r-l,1+r-2*l,3-l+19*d,3+2*r-4*l,3-3*l,3+r-4*l]
    pair=3+r-Q(15,100)-3*l
    leading=3-2*l+g
    fill=[4+2*g-l-2*r,4+g-2*l-r,4+g-3*l,4+20*d-l-r,2-l-r,4-l-4*r,2-2*l]
    assert max(other)<0 and pair==-Q(3,1400)-3*e and leading==-2*e
    assert max(fill)==-Q(1,200)-2*e
    assert fill[0]==-Q(1,7)-Q(1,100)-e and fill[2]==-Q(2,7)-3*e
    assert 4-3*l>0 and 3+r-3*l>0
    assert Q(1,2)+Q(23,128)<1 and Q(1,2)+Q(1,4)+Q(20,128)<1
    assert Q(1,2)+Q(1,2)+Q(1,128)>1
    print(e, "largest power", max(other+fill+[pair,leading]), "pair",pair)

if __name__=="__main__":
    # All inequalities are affine in e when written term by term.
    for e in [Q(0),Q(1,100)]:
        audit(e)
    print("fixed difference order, seam budgets and lost-gain checks passed")
