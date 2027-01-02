# printed against averaged majorant on two sign patterns that occur in (1973); SU(2) numbers from refG_ti.out / refG_ti2.out
import math,itertools,ast
src=open('refG_signpat.py').read().split("best=None")[0]; exec(src)
def triples(A):
    out=[]
    for sg in itertools.product((0,-1),repeat=3):
        n=0
        for x in sites:
            ok=True
            for k in range(3):
                i,j=(k+1)%3,(k+2)%3
                v=add(add(x,E[i],sg[i]),E[j],sg[j])
                if (k,v) not in A: ok=False;break
            n+=ok
        out.append(n)
    return out
def load(f): return {(int(a),(int(b)%3,int(b)//3%3,int(b)//9)) for a,b in (l.split() for l in open(f) if l.strip())}
lZs=0.00667; lY3=.35033
for name,f,lz,err in (("B, 11 faces","refG_patB.txt",math.log(1.012357016),0),("A, 51 faces","refG_patA.txt",.11063,.00272)):
    A=load(f); assert isdual(A); N6,n3=stats(A); t=triples(A)
    print(name,": occurs as {p: eps^dp=+1}; unit cubes with six active faces",N6,"; printed triples with three active faces",n3,"; octant triples",t,"sum",sum(t))
    print("   log Z(A) = %.5f +- %.5f ; log R/(Phi(2b)^|A|/Phi(b)^162) = log Z(A) - 2 log Z_* = %.5f"%(lz,err,lz-2*lZs))
    pr=math.log(1.008)+n3*math.log(1.04023); av=math.log(1.008)+sum(t)/8*math.log(1.04023)
    print("   log of the majorant factor: printed triples %.5f -> %s ;  geometric mean over octants %.5f -> %s"%(pr,"R<=U_1 FAILS" if lz-3*err-2*lZs-.004>pr else ("(1965) itself fails, U_1 bound not violated" if lz>pr else "ok"),av,"ok" if lz-2*lZs<=av else "FAILS"))
    print("   corrected lemma with the true Y_3: (sum/216) log Y_3 = %.5f >= log Z(A): %s"%(sum(t)/216*lY3,sum(t)/216*lY3+1e-3>=lz-3*err))
