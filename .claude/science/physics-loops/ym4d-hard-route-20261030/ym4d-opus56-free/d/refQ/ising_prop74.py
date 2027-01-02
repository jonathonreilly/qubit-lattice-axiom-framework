# Prop. 7.4 on an exactly solvable model: 2D Ising, high-temperature phase, charge group Z/2 (spin flip).
# Same structure as Section 5.5: Z^g(M3,M4), g = 0,1 = closing twist by the spin flip in direction 3; T_3, T_4^g >= 0;
# average over g kills the odd sector in y_g and leaves K^2 in y_g^2.  Every constant in the proof must hold here as well.
# Exact spectrum (Kaufman): even states = even number of fermions with antiperiodic momenta, odd states = odd number, periodic momenta.
import math
def eps(K,q):
    # isotropic: cosh eps = cosh 2K coth 2K - cos q
    c=math.cosh(2*K)/math.tanh(2*K)-math.cos(q)
    return math.acosh(max(1.0,c))
def spec(K,L):
    A=[eps(K,math.pi*(2*j+1)/L) for j in range(L)]
    P=[eps(K,2*math.pi*j/L) for j in range(L)]        # T > Tc : eps(0) > 0, odd number of fermions
    return A,P
cache={}
def sp(K,L):
    if (K,L) not in cache: cache[(K,L)]=spec(K,L)
    return cache[(K,L)]
def lnl1(K,L):   # log of the top eigenvalue (constant per site dropped consistently)
    A,P=sp(K,L); return 0.5*math.fsum(A)
def NK(K,M3,L):
    A,P=sp(K,L)
    a=[math.exp(-M3*e) for e in A]; p=[math.exp(-M3*e) for e in P]
    # (1/2)(prod(1+x)+prod(1-x)) - 1 , small numbers: use elementary expm1/log1p
    s1=math.fsum(math.log1p(x) for x in a); s2=math.fsum(math.log1p(-x) for x in a)
    N=0.5*(math.expm1(s1)+math.expm1(s2))
    # improve when tiny: second order sum over pairs
    if N<1e-9:
        S=math.fsum(a); S2=math.fsum(x*x for x in a); N=(S*S-S2)/2
    t1=math.fsum(math.log1p(x) for x in p); t2=math.fsum(math.log1p(-x) for x in p)
    r=math.exp(M3*(0.5*math.fsum(P)-0.5*math.fsum(A)))
    Kc=r*0.5*(math.expm1(t1)-math.expm1(t2))
    return N,Kc
def F(K,M3,L):
    N,Kc=NK(K,M3,L); return M3*lnl1(K,L)+math.log1p(N+Kc)
bad=0;tot=0;rows=[];tight=0
def chk(x,y,name,info):
    global bad,tot,tight
    tot+=1
    if x>y*(1+1e-9)+1e-13:
        bad+=1; print('VIOLATION',name,info,x,y)
Kc_=0.5*math.log(1+math.sqrt(2))
# consistency of the two frames
for K in (0.2,0.3,0.4):
    d=max(abs(F(K,a,b)-F(K,b,a)-0) for a in range(2,9) for b in range(2,9))
    rows.append('K=%.2f: max |F(a,b)-F(b,a)| = %.1e'%(K,d))
for K in [0.15,0.2,0.25,0.3,0.33,0.36,0.38,0.40,0.41,0.42,0.43]:
    for M in range(2,121):
        Phi=4*F(K,M,M)-F(K,2*M,2*M)
        if not (1e-9<Phi<=0.02): continue
        th=13*Phi; N0,_=NK(K,M,2*M); u=max(th*th,16*N0)
        chk(u,0.2176,'u',(K,M))
        # free energy per site by Richardson: f = lim F/|b| ; E>=0
        f=lnl1(K,64*M)/(64*M)
        Nk=N0
        for k in range(0,3):
            a=2**k*M; b=2**(k+1)*M; Th=th**(2**(k+1))
            N,Kc=NK(K,a,b)
            chk(N+Kc,0.052*th**(2**k),'N+K',(K,M,k))
            r=math.exp(a*(2*lnl1(K,b)-lnl1(K,2*b)))
            N2,_=NK(K,a,2*b)
            chk(math.log(r) if r>1 else 0,Th/39,'r',(K,M,k))
            chk(1+N2,r*((1+N)**2+Kc**2),'step',(K,M,k))
            chk(N2,2.02*N+0.03*Th,'N2',(K,M,k))
            N3,_=NK(K,2*a,2*b); chk(N3,N2*N2,'sq',(K,M,k)); chk(N3,u**(2**(k+1))/16,'ind',(K,M,k))
            for M4 in range(b,2*b+1,max(1,b//7)):
                NN,_=NK(K,a,M4); chk(NN,0.2*u**(2**k),'allM4',(K,M,k,M4))
                A,P=sp(K,M4); e=sorted(A); gap=e[0]+e[1]
                chk(-math.log(u)/M,gap,'conclusion',(K,M,M4))
        m1=eps(K,0.0)
        if M%5==0 or M<8: rows.append('K %.2f M %3d  m1*M %.2f Phi %.2e  -log(u)/M / (neutral gap at 2M) = %.3f   full gap bound/(gap) %.3f'%(K,M,m1*M,Phi,-math.log(u)/M/(lambda e:e[0]+e[1])(sorted(sp(K,2*M)[0])),-math.log(th)/M/( sp(K,2*M)[1][0]+0.5*math.fsum(sp(K,2*M)[0])*1-0.5*math.fsum(sp(K,2*M)[1]))))
print('\n'.join(rows)); print('inequalities tested',tot,'violations',bad)
