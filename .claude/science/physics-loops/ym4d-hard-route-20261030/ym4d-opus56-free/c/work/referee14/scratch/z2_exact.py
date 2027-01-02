# Z2, d=3, exact rational arithmetic: C.5(a),(b) on small tori, computed as sums over closed surfaces / with sources (no cancellation)
from fractions import Fraction as Fr
import itertools, random
def run(n,t,seed=None):
    n0,n1,n2=n; V=n0*n1*n2
    idx=lambda x,y,z:(x%n0)+n0*((y%n1)+n1*(z%n2))
    link=lambda mu,x,y,z:3*idx(x,y,z)+mu
    pl=[]
    for z in range(n2):
        for y in range(n1):
            for x in range(n0):
                c=(x,y,z)
                for (m,nu) in ((0,1),(0,2),(1,2)):
                    e=[0,0,0];e[m]=1;f=[0,0,0];f[nu]=1
                    ls=[link(m,*c),link(nu,x+e[0],y+e[1],z+e[2]),link(m,x+f[0],y+f[1],z+f[2]),link(nu,*c)]
                    b=0
                    for l in ls: b^=1<<l
                    pl.append((b,(m,nu),c))
    # dynamic programming over chains: state = boundary (mod 2) and parity of the crossing with the twist line; exact polynomial sums
    st={(0,0):Fr(1)}
    # order plaquettes so that boundaries close quickly: natural order in z
    for b,pp,c in pl:
        w=t[pp]; tw=1 if (pp==(0,1) and c[0]==0 and c[1]==0) else 0
        new={}
        for (s,p),v in st.items():
            new[(s,p)]=new.get((s,p),0)+v
            k=(s^b,p^tw); new[k]=new.get(k,0)+v*w
        st=new
        if len(st)>400000: return None
    return st,link
def chk(n,t):
    r=run(n,t)
    if r is None: return None
    st,link=r
    E=st.get((0,0),Fr(0));O=st.get((0,1),Fr(0));Z=E+O;o=O/Z
    out=[]
    n0,n1,n2=n
    for R in range(1,n1//2+1):
        b=0
        for x in range(n0): b^=1<<link(0,x,0,0); b^=1<<link(0,x,R,0)
        c=(st.get((b,0),Fr(0))+st.get((b,1),Fr(0)))/Z
        out.append(("c",R,float(c),float(c)/(2*float(o)**(R/n1))))
        for T in range(1,n0):
            b=0
            for x in range(T): b^=1<<link(0,x,0,0); b^=1<<link(0,x,R,0)
            for y in range(R): b^=1<<link(1,0,y,0); b^=1<<link(1,T,y,0)
            w=(st.get((b,0),Fr(0))+st.get((b,1),Fr(0)))/Z
            out.append(("W",(T,R),float(w),float(w)/(2**(T/n0)*float(o)**(T*R/(n0*n1))*2**(T/n0))))
    return float(o),out
random.seed(5); mx={}
for n in ((2,2,1),(1,2,1),(1,4,1),(2,4,1),(3,2,1),(1,2,2),(2,2,2)):
    worst=0;ww=0
    for tr in range(6 if n!=(2,2,2) else 2):
        sc=random.choice([Fr(1,50),Fr(1,10),Fr(1,3),Fr(3,5),Fr(9,10)])
        t={p:sc*Fr(random.randint(50,100),100) for p in ((0,1),(0,2),(1,2))}
        r=chk(n,t)
        if r is None: continue
        for a in r[1]:
            if a[0]=="c": worst=max(worst,a[3])
            else: ww=max(ww,a[3])
    print(n,"max c_R/bound %.12f  max W/(general bound (4 o^(R/n1))^(T/n0)) %.6f"%(worst,ww))
