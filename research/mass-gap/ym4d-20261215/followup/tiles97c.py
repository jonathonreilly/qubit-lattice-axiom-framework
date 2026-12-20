"""LC97c grid and operator checks, standard Python 3 and rational arithmetic."""
from fractions import Fraction as Q

def matmul(x, y):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*y))
                 for row in x)

def power(x,n):
    out = tuple(tuple(Q(i==j) for i in range(3)) for j in range(3))
    for _ in range(n):
        out = matmul(out,x)
    return out

def add(x,y):
    return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(x,y))

def trace(mat):
    return sum(mat[i][i] for i in range(3))

def grids():
    cases = 0
    for s in range(6,130):
        for m in range(2, s//2):
            w = m + 1
            r = 2**((s//w).bit_length()-1)
            assert r*w <= s < 2*r*w and r*m*4 >= s
            # Every terminal support lies inside its slab even when reversed.
            sets = [{j*w+i for i in range(1,w)} for j in range(r)]
            assert len(set.union(*sets)) == r*m
            assert s-(r-1)*w >= w
            padded = Q(s,r)
            assert w <= padded < 2*w and (r//2-1)*2*w+padded <= s
            cases += 1
    print("side and open cube sizes", cases)

def models():
    tests = 0
    for n in (4,8,16):
        for r in (Q(1,4), Q(1,2), Q(3,4)):
            u,v = (n,n,1),(1,-1,0)
            norm = 2*n*n+1
            R = tuple(tuple(Q(x*y,norm)+r*z*t/2 for y,t in zip(u,v))
                      for x,z in zip(u,v))
            assert min(map(min,R)) > 0
            good = ((1,0,0),(0,1,0),(0,0,0))
            bad = ((0,0,0),(0,0,0),(0,0,1))
            F = matmul(matmul(good,R),good)
            eta2 = Q(1,norm)
            top = 1-eta2
            K = 3
            assert power(R,2*K)[2][2] == eta2
            assert trace(F) == top+r
            for d in (1,2,4,8):
                full, kept = power(R,d),power(F,d)
                assert trace(full)==1+r**d and trace(kept)==top**d+r**d
                visits = tuple((0,0,0) for _ in range(3))
                for j in range(d+1):
                    visits = add(visits,matmul(matmul(power(R,j),bad),power(R,d-j)))
                assert all(0 <= full[i][j]-kept[i][j] <= visits[i][j]
                           for i in range(3) for j in range(3))
                c = trace(kept)/trace(full)
                c2 = trace(power(F,2*d))/trace(power(R,2*d))
                p = trace(power(R,2*d))/trace(full)**2
                pm = trace(power(F,2*d))/trace(kept)**2
                assert pm/p == c2/c**2
                assert trace(kept)/top**d > trace(full) > trace(kept)
                assert pm != p  # the lost normalization cannot be set to one
                tests += 1
    print("normalized heat increase, visit counts and affinity ratios", tests)

if __name__ == "__main__":
    grids()
    models()
