"""Outward integer diagnostics. Invoke with python3 -I -B check.py."""
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arithmetic import Box, S, box, coeffs, envelope, fusion, log1, loop_overlap, pm, sumdim, up
import tetrahedron


def cube_loops_check():
    # Geometric normalization from the cube graph, independently of the orbit count.
    loops = set()
    def visit(p):
        for i in (1, 2, 4):
            n = p[-1]^i
            if n == p[0] and len(p) in (4, 6):
                loops.add(tuple(sorted(tuple(sorted(e)) for e in zip(p,p[1:]+[n]))))
            if n not in p and len(p)<6:
                visit(p+[n])
    for v in range(8):
        visit([v])
    assert [sum(len(c)==l for c in loops) for l in (4,6)] == [6,16]


def quaternion_sign(a,b):
    if a == b and a:
        return -1
    if not a or not b or (a,b) in ((1,2),(2,3),(3,1)):
        return 1
    return -1


def triad_moment(r):
    # Each independent edge occurs twice. E[u_i u_j] is diagonal.
    # For four outward triangles all first characters are real,
    # hence reversing an entire triangle has no effect.
    axes = range(4)
    faces = list(combinations(axes, 3))
    edges = list(combinations(axes, 2))
    idx = {edge:i for i,edge in enumerate(edges)}
    counts = [0]*7
    for colors in product(axes, repeat=6):
        sign = 1
        for i,j,k in faces:
            a,b,c = [colors[idx[e]] for e in ((i,j),(j,k),(i,k))]
            if a^b^c:
                sign = 0
                break
            sign *= quaternion_sign(a,b)*quaternion_sign(a^b,c)*(-1 if c else 1)
        counts[colors.count(0)] += sign
    m = (1+3*r[2])/4
    v = (1-m)/3
    value = sum(ct*m**j*v**(6-j) for j,ct in enumerate(counts))
    # Normalization by the Haar fundamental tetrahedral sphere:
    # E prod Re(U_triangle) = 2^(2-4)/2^4 = 1/64.
    assert Fraction(sum(counts), 4**6) == Fraction(1,64)
    return value


def chain_values(r, size=65, cut=48):
    # In truncated character coordinates, a_n goes to r_n^4 sum_m G_nm a_m.
    t = [z**4 for z in r[:cut+1]]
    gram = [[fusion(r,i,j) for j in range(cut+1)] for i in range(cut+1)]
    mat = [[t[i]*x for x in row] for i,row in enumerate(gram)]
    coef = [box(1)] + [box(0)]*cut
    z = [box(1),box(1)]
    norm = 1+sumdim(r,4)
    err = envelope(r,4,cut+1)
    for n in range(2,size+1):
        coef = [sum(u*v for u,v in zip(row,coef)) for row in mat]
        value = sum(u*v for u,v in zip(gram[0],coef))
        z.append(value+pm((n-1)*norm**(n-2)*err))
    return {n:log1(z[n]*z[n-2]/(z[n-1]**2)) for n in (2,3,4,5,8,17,33,size)}


def run(b):
    r,H = coeffs(b,100)
    s,H2 = coeffs(2*b,15)
    A = 1+sumdim(r,6)
    d = chain_values(r)
    K = [box(0)] + [(n+1)*r[n]**5 for n in range(1,12)]
    # Positive character product computes moments of K5-1. Its uniform tail
    # is at most envelope(r,5,12); the finite polynomial is bounded by 1.
    h2 = sum(K[i]*K[j]*fusion(r,i,j) for i in range(1,12) for j in range(1,12))
    h2 += pm(3*envelope(r,5,12))
    m=(1+3*r[2])/4
    v=(1-m)/3
    c4=4*r[1]**4
    e4=sumdim(r,4,2)
    M3=c4**3*(m**3+3*v**3) + pm(3*e4*(c4+e4)**2)
    c3=4*r[1]**3
    e3=sumdim(r,3,2)
    M4=c3**4*triad_moment(r) + pm(4*e3*(c3+e3)**3)
    t=A-1
    Z2=1+2*t+h2
    Z3=1+3*t+3*h2+M3
    Z4=1+4*t+6*h2+4*M3+M4
    DL=log1(Z3*A**3/Z2**3)
    DS=log1(1+sumdim(r,12))
    D15=log1(Z4*Z2**6/(Z3**4*A**4))-DS
    B=[loop_overlap(r,a) for a in (1,2,3)]
    norms=[n*x**2 for n,x in zip((6,12,4),B)]
    norm=(H2/H**2)**6*(1+sumdim(s,6))
    low=A**2+r[1]**4*norms[0]+r[1]**6*(norms[1]+norms[2])
    Z16=low+up(r[1]**8*(norm-A**2-sum(norms)))
    # Exact spectral families at total label eight. Products of marked
    # sphere-face weights compute the overlaps on the two-square modes.
    c = [( (n*r[n-1] if n else 0)+(n+2)*r[n+1])/(n+1)
         for n in range(12)]
    # c_n is bounded by 2 since the marked weight is chi_1 times w.
    two = sum((n+1)**2*c[n]**2*r[n]**4 for n in range(12)) + pm(4*envelope(r,4,12))
    # Character 2 overlap on a square boundary, using chi_2 chi_n fusion.
    adj = sum((i+1)*(j+1)*r[i]*r[j]**5 for j in range(12)
              for i in range(abs(j-2),j+3,2)) + up(6*15**2*r[12]**5)
    eight = [6*B[2]**2, 3*two**2, 6*adj**2, (12*4*(two-B[1]/2)**2)/3]
    weights = [r[1]**8, r[1]**8, r[2]**4, r[1]**6*r[2]]
    low += sum(x*y for x,y in zip(eight,weights))
    Z16 = low + up(r[1]**10*(norm-A**2-sum(norms)-sum(eight)))
    precise_dl,precise_d15,leaf18,leaf19=tetrahedron.run(b,report=False)
    assert precise_dl.lo <= DL.hi and DL.lo <= precise_dl.hi
    assert precise_d15.lo <= D15.hi and D15.lo <= precise_d15.hi
    DL,D15=precise_dl,precise_d15
    cell=log1(Z16)-8*log1(A)-24*d[3]-32*DL-8*DS-16*D15
    # Book third difference: exact first three moments in the character basis.
    h3=box(0)
    for i,j,k in product(range(1,12),repeat=3):
        h3 += K[i]*K[j]*K[k]*sum(fusion(r,l,k) for l in range(abs(i-j),i+j+1,2))
    h3 += pm(7*envelope(r,5,12))
    Mbook=1+3*t+3*h2+h3
    book=log1(Mbook*A**3/Z2**3)
    a16=cell+420*d[4]+24*book
    # Four-disk cycle. Its proper edge subsets are just open paths.
    # The fourfold product of centered kernels h=K4-1 has positive trace:
    # the fundamental term alone is a lower bound by eigenvalue monotonicity.
    # Recover the open three-edge moment directly in the character basis:
    # conditional expectations at its two leaves are K5-1.
    m3path=sum(r[n]**4*sum(K[i]*fusion(r,i,n) for i in range(1,12))**2
               for n in range(1,12)) + pm(10*envelope(r,4,12)+10*envelope(r,5,12))
    m4cycle=c4**4*(m**4+3*v**4)+up(4*e4*(c4+e4)**3)
    cycle=1+4*t+4*h2+2*t**2+4*m3path+m4cycle
    open3=1+3*t+2*h2+t**2+m3path
    fan4=log1(cycle*Z2**4/open3**4)
    a18=leaf18+60*fan4
    a19=leaf19+192*d[5]
    h=r[1]**4
    var=1+3*r[2]-(2*r[1])**2
    E=sumdim(r,4,2)
    tr=1+h*(1+3*r[2])+E
    rho=Box((h*var/tr**2).lo,(h*var+E).hi)
    print("beta",b)
    for tag,x in [('A',A),('B1',B[0]),('B2',B[1]),('B3',B[2]),('norm2',norm),
                  ('Z16',Z16),('D_loop',DL),('D_sphere',DS),('D15',D15),('D_cell',cell),
                  ('D_book3',book),('a14/site',32*DL+8*DS),('a15/site',16*D15),
                  ('a16/site',a16),('D_fan4',fan4),('a18/site',a18),('a19/site',a19),('rho per four sites',rho)]:
        print(tag,x.display(8))
    for j,x in d.items():
        print("D_path",4*j,x.display(8))
    for k,x in [(14,32*DL+8*DS),(15,16*D15),(16,a16),(18,a18),(19,a19)]:
        assert max(abs(x.hi),abs(x.lo))*256*5**(k-8) < S*4**(k-8)
    assert all(x.lo>0 for x in d.values())


if __name__ == '__main__':
    cube_loops_check()
    for beta in (Fraction(1),Fraction(7,10)):
        run(beta)
