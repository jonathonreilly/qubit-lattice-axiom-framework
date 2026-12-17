"""Exact finite controls for MA49. No Wilson sampling or floating point gates."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb

def tilted(s):
    # Haar x0^(2k) moments on S^3 are Catalan(k)/4^k.
    # Separate positive series for partition, first moment and second moment.
    z = m = q = F(0)
    a = F(1)
    K = 2*s+32
    for k in range(K):
        z += a
        m += a*s/(2*k+4)
        q += a*(2*k+1)/(2*k+4)
        a *= F(s*s,4*(k+1)*(k+2))
    # Ratios decrease. Both other omitted coefficients are at most one.
    r = F(s*s,4*(K+1)*(K+2))
    assert 0 <= r < 1 and s <= 2*K+4
    tail = a/(1-r)
    varlo = q/(z+tail)-((m+tail)/z)**2
    wlo,whi = 1-(q+tail)/z,1-q/(z+tail)
    assert varlo >= whi/(3+2*s)
    assert wlo >= F(3,4+s)
    b = max(F(2),F(s,6))
    assert 36*b*b*min(varlo,wlo/3) >= 1
    assert whi <= F(27,2)*b*varlo and 1 <= F(27,2)*b*wlo/3
    assert tail*10**30 < z
    return "tilt %d   1e6 * lower Var(x0) floor %d" % (s, (10**6*varlo)//1)

def moments(x,t,c=6):
    # Direct noncentral Gaussian moments for the cubic in ambient coordinates.
    raw=[]
    for xi in x:
        m=[F(1),xi]
        for k in range(2,7):
            m.append(xi*m[-1]+(k-1)*t*m[-2])
        raw.append(m)
    terms=[[(F(1),())]]
    for i in range(4):
        terms.append([((3+c*t)/2,(i,))]+[(-F(1,2),(i,j,j)) for j in range(4)])
    def expect(indices):
        p=F(1)
        for i,r in enumerate(raw):
            p*=r[indices.count(i)]
        return p
    return [[sum(a*b*expect(i+j) for a,i in row for b,j in col)
             for col in terms] for row in terms]

def frame(x,t):
    a,b,c,d=x
    # First column is evaluation, then radial, then left quaternion fields.
    cols=[(1,)+x,(0,)+x,(0,-b,a,-d,c),(0,-c,d,a,-b),(0,-d,-c,b,a)]
    return list(zip(cols,[1,6*t*t+3*t**3]+[t+t*t+3*t**3]*3))

def corrected():
    X=(F(1,2),)*4
    Y=(F(0),F(3,5),F(4,5),F(0))
    ij=list(product(range(5),repeat=2))
    C={(i,j):F((i+1)*(3*j+2)%11-5,3) for i,j in ij}
    for t in (F(1,2),F(1,9),F(1,25)):
        A,B=moments(X,t),moments(Y,t)
        for x,M in ((X,A),(Y,B)):
            assert tuple(M[0][1:])==x
            assert tuple(moments(x,t,c=4)[0][1:])!=x
            for i,j in ij:
                assert M[i][j]==sum(w*v[i]*v[j] for v,w in frame(x,t))
            radial=sum(x[i]*x[j]*M[i+1][j+1] for i,j in product(range(4),repeat=2))-1
            assert radial!=t
        direct=sum(C[i,j]*C[k,l]*A[i][k]*B[j][l] for i,j in ij for k,l in ij)
        expanded=[F(0)]*3
        for (u,w),(v,r) in product(frame(X,t),frame(Y,t)):
            d=(u[0]==0)+(v[0]==0)
            expanded[d]+=w*r*sum(C[i,j]*u[i]*v[j] for i,j in ij)**2
        assert sum(expanded)==direct and sum(expanded[:2])!=direct
        print("noise t",t,"two-link second moment",direct,"mixed term",expanded[2])

def shift(x,i,n):
    return tuple((u+(j==i))%n for j,u in enumerate(x))

def face(x,i,j,n):
    return {(x,i),(shift(x,i,n),j),(shift(x,j,n),i),(x,j)}

def torus(n):
    vertices=list(product(range(n),repeat=3))
    for x in vertices:
        for i,j in combinations(range(3),2):
            p=face(x,i,j,n)
            assert len({(k,sum(y)%2) for y,k in p})==4
            assert len({k for y,k in p})!=4
    if n!=4:
        return
    bases=[x for x in vertices if all(u%2==0 for u in x)]
    masks=[]
    for x in bases:
        row=[]
        for h in vertices:
            z=tuple((a+b)%n for a,b in zip(x,h))
            row.append(sum(1<<(3*vertices.index(y)+k) for y,k in face(z,0,1,n)))
        masks.append(row)
    M=len(bases)
    per=[]
    for k in range(1,M+1):
        reps=set()
        for S in combinations(range(M),k):
            orbit=[]
            for i in range(n**3):
                mask=0
                for j in S:
                    mask |= masks[j][i]
                assert mask.bit_count()==4*k
                orbit.append(mask)
            reps.add(min(orbit))
        # The even subgroup of this four-torus is (Z/2)^3.
        fixed=comb(M,k)+(7*comb(M//2,k//2) if k%2==0 else 0)
        assert len(reps)*M==fixed and len(reps)*M>=comb(M,k)
        per.append(len(reps))
    print("four-torus orbits by nonempty subset size",per)

if __name__=="__main__":
    for s in (0,1,3,12,30,60,100):
        print(tilted(s))
    corrected()
    torus(4)
    torus(6)
