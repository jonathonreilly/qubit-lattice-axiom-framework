# refJ_tower3.py (referee J).  Uses refJ_tower2.py.  On the complete finite tower (all 11 cubic structures) test, exactly:
#  (E)  the exchange identity behind (1893), pair by pair, for EVERY crossing-symmetric coupling, no other constraint used;
#  (M)  centring: first moments of the reading vanish (T uses omega(y_i)=0);        (U) the sum rule (1895);
#  (1893),(2158) as stated in T, on the solution space of the constraints;          (2157) again;
#  (P)  P on the circular columns vanishes ((1521));  (2148) no contact on circular outputs;  (2173) the mixed contact.
from fractions import Fraction as Q
import random, sys, os
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'refJ_tower.py')).read(); exec(src[:src.rindex("if __name__=='__main__':")])
src=open(os.path.join(here,'refJ_tower2.py')).read(); a=src.index('# ---------- d=4 gauge'); exec(src[a:src.rindex("if __name__=='__main__':")])

def add(rows,n):
    r=[Q(0)]*n
    for f,w in rows:
        for k,v in enumerate(w):
            if v: r[k]+=f*v
    return r
if __name__=='__main__':
    random.seed(21)
    for N in (2,3,4):
        so=Q(random.randint(2,9),random.randint(1,4)); s=[]
        while len(s)<N:
            v=Q(random.randint(1,12),random.randint(1,4))
            if v not in s and v!=so: s.append(v)
        c=[Q(random.choice([-3,-2,-1,1,2,3]),random.randint(1,3)) for _ in range(N)]
        # only crossing (diagonal consistency) as constraint:
        idx,eqs,gterm,ent,coeff=build2(so,s,c,1,gauge='none',bounded=False); n=len(idx)
        res=lambda i,j,e1,e2: residue(so,s,idx,gterm,ent,i,j,e1,e2)
        a=lambda i,j: res(i,j,'zz','zz')
        II=lambda i,j: add([(1,res(i,j,'z1','z1')),(1,res(i,j,'z2','z2'))],n)
        Iz=lambda i,j: res(i,j,'z1','zz'); zI=lambda i,j: res(i,j,'zz','z1')
        nsC=nullspace(eqs,n) if eqs else [[Q(1) if r==k else Q(0) for r in range(n)] for k in range(n)]
        bad=0; cnt=0
        for i in range(N):
            for j in range(N):
                L=add([(6*s[j]*(4/s[i]+4*(so+s[j])/s[i]**2),a(i,j)),(-6*s[j]*Q(16,3)/s[i]**2,II(i,j)),(-6*s[j]*Q(16,3)/s[i],zI(i,j)),(-6*s[j]*8/s[i],Iz(i,j))],n)
                Rr=add([(24*(s[i]+so+s[j])/s[i],a(j,i)),(-48*s[j]/s[i],Iz(j,i)),(-32/s[i],II(j,i)),(-32*s[j]/s[i],zI(j,i))],n)
                for v in nsC:
                    x=ap(L,v); y=ap(Rr,v)
                    if x or y:
                        cnt+=1; bad+= (x!=y)
        print('N=%d so=%s s=%s'%(N,so,[str(x) for x in s]))
        print('  (E) pairwise exchange identity, all couplings: %d nontrivial instances, %d violated'%(cnt,bad))
        # full constraints
        def body():
            def count(fs):
                """fs: list of functionals that should vanish; returns number of basis vectors violating"""
                return sum(any(ap(f,v) for f in fs) for v in ns)
            print('  solution space dim %d'%len(ns))
            print('  (M) centring  sum_i c_i v_ij/s_i = 0 for zz|z1 and z1|zz : violated by',count([add([(c[i]/s[i],f(i,j)) for i in range(N)],n) for j in range(N) for f in (zI,Iz)]))
            print('  (U) (1895)  sum_i c_i/s_i <out|R_ji|m Z D_a> = 0, all outputs : violated by',count([add([(c[i]/s[i],res(j,i,e,f)) for i in range(N)],n) for j in range(N) for (e,f) in (('zz','z1'),('z1','z1'),('dd','z1'),('z2','z2'),('12','z2'))]))
            full=[];full2=[];c57=[]
            for j in range(N):
                # (1893): 4(1-P)hz : F(0)-P ; second moments of the bounded total = poles only (odd/even polynomial parts are constants)
                lhsA=[(6*s[j]*4,add([(c[i]/s[i],a(i,j)) for i in range(N)],n))]
                lhsB=[(6*s[j]*4*(so+s[j])*c[i]/s[i]**2,a(i,j)) for i in range(N)]+[(-6*s[j]*Q(16,3)*c[i]/s[i]**2,II(i,j)) for i in range(N)]
                Cg=[(24*c[i],a(j,i)) for i in range(N)]
                dz=[(24*(so+s[j])*c[i]/s[i],a(j,i)) for i in range(N)]+[(-48*s[j]*c[i]/s[i],Iz(j,i)) for i in range(N)]
                neg=lambda L:[(-f,w) for f,w in L]
                full.append(add(lhsA+lhsB+neg(Cg)+neg(dz),n))
                # (2158): 4 L_z h z with omega(1)=F(0)=0 here, i.e. only second moments = exterior data
                full2.append(add(lhsB+neg(dz),n))
                c57.append(add(Cg+[(4*6*s[j],P('zz','zz',j))],n))
            print('  (1893) violated by',count(full),';  (2158) violated by',count(full2),';  (2157) violated by',count(c57))
            print('  (P) (1521) P on circular columns: dd|dd, 12|12 : violated by',count([P(e,e,l) for l in range(N) for e in ('dd','12')]),
                  ' ;  P(z1|z1)+P(z2|z2) nonzero for',count([add([(1,P('z1','z1',l)),(1,P('z2','z2',l))],n) for l in range(N)]),' ;  P(zz|zz) nonzero for',count([P('zz','zz',l) for l in range(N)]))
            print('  (2148) sum_i c_i <circ|R_li|c> = 0 : input z:',count([add([(c[i],res(l,i,'dd','zz')) for i in range(N)],n) for l in range(N)]),
                  ' input circular:',count([add([(c[i],res(l,i,e,e)) for i in range(N)],n) for l in range(N) for e in ('dd','12')]))
            # (2173)
            f73=[]
            for l in range(N):
                f73.append(add([(24*c[k]*Q(1,2),res(l,k,'z1','zz')) for k in range(N)]+[(-24*c[k]*Q(1,12),res(l,k,'z1','dd')) for k in range(N)]+[(-24*c[k]*Q(1,6),res(l,k,'z2','12')) for k in range(N)]
                           +[(-8,P('z1','z1',l)),(-8,P('z2','z2',l))],n))
            print('  (2173) violated by',count(f73))
        for variant in ('bounded entries only','+ helicity flips tend to 0 (true for a measure)','+ also P=0 on circular columns'):
          idx,eqs,gterm,ent,coeff=build2(so,s,c,1)
          P=lambda e1,e2,l: coeff(l,e1,e2,0)
          if variant[0]=='+':
            for l in range(N):
              eqs+=[P('zz','dd',l),P('dd','zz',l),add([(1,P('z1','z1',l)),(-1,P('z2','z2',l))],n),add([(Q(1,4),P('dd','dd',l)),(-1,P('12','12',l))],n)]
          if 'circular' in variant:
            for l in range(N): eqs.append(add([(Q(1,4),P('dd','dd',l)),(1,P('12','12',l))],n))
          eqs=[r for r in eqs if any(r)]; ns=nullspace(eqs,n)
          print(' variant:',variant)
          body()
