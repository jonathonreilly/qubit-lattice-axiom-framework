# refJ_toy3.py (referee J): exact test, in the finite tower model, of the symmetric trace row (1894)
# (hence of (1837), (1839) for the longitudinal output row) for bounded combinations, and size of the
# two terms dropped by (1895).  f~(s)=int fhat/(s+q^2).  Coefficient of f~(s_i) g~(s_j).
from fractions import Fraction as Q
import random, os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'refJ_toy.py')).read().split("if __name__=='__main__':")[0]
exec(src)
src2=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'refJ_toy2.py')).read()
a=src2.index('def contr('); b=src2.rindex("if __name__=='__main__':")
exec(src2[a:b])
def polys4(G,so,sj):
    xs=[];zz=[];II=[];Iz=[];zI=[]
    for (qx,qy) in [(1,0),(2,0),(3,1),(5,2),(1,1)]:
        r=[Q(1,3),Q(-2,7)]; w=[r[0]+qx,r[1]+qy]
        A,B,C,D=contr(G,so,sj,w,r,Q(3,2))
        xs.append(Q(qx*qx+qy*qy)); zz.append(A); II.append(B); Iz.append(qx*C[0]+qy*C[1]); zI.append(qx*D[0]+qy*D[1])
    return fitpoly(xs,zz),fitpoly(xs,II),fitpoly(xs,Iz),fitpoly(xs,zI)
def row(coefs,side,so,si,sj):
    """[...] of (1894): exchange i (test f through f~(s_i)), input j (h_g = 6 s_j^2 g~(s_j)); returns total and the I-parts"""
    zz=II=Iz=zI=[Q(0)]*5
    for nm,cf in coefs.items():
        P4=polys4(STR[nm][side],so,sj)
        zz,II,Iz,zI=[[x+cf*y for x,y in zip(o,n_)] for o,n_ in zip((zz,II,Iz,zI),P4)]
    x=-si; pre=6*sj**2/sj
    # omega(f)-> N(-si) f~ ; omega(Delta f) -> -q^2 -> +si ; omega(d_i f) -> -i q_i
    t1=so*ev(zz,x); t2=si*ev(zz,x)
    t3=Q(4,3)*ev(zI,x)          # (4i/3) L_z omega(d_i f) m h I_i : i*(-i)=1
    t4=sj*ev(zz,x)
    t5=2*ev(Iz,x)               # 2 i m_o L_i omega(d_i f) h z : 2i*(-i)=2
    t6=-Q(4,3)*ev(II,x)
    return pre*(t1+t2+t3+t4+t5+t6), pre*t3, pre*t6
random.seed(23)
print('(1894) symmetric under f<->g ?  difference and the two I-terms')
for t in range(8):
    a_,d_,e_=[Q(random.randint(-5,5),random.randint(1,3)) for _ in range(3)]
    c_=2*d_-6*a_-2*e_
    co={'G2':a_,'G2t':a_,'G3':c_,'G4':d_,'G1':e_}
    so,si,sj=[Q(random.randint(1,9),random.randint(1,5)) for _ in range(3)]
    A,z1,z2=row(co,0,so,si,sj); B,y1,y2=row(co,1,so,sj,si)
    print('  so,si,sj=',so,si,sj,'  row(f_i,g_j)=',A,' row(g_j,f_i)=',B,' diff=',A-B,'  I-terms:',z1,z2,' sum=',z1+z2)
