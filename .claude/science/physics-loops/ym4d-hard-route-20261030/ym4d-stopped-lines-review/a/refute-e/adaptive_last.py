"""Structured models for points the random searches could not reach.
(1) Average over the last object, (1385).  One rooted object with a=3 hidden bits and a visible odd coordinate; 8 bit-free last objects,
    one for every possible mark.  The wrong price ctrl=3 (last price only at single marks, no factor s^-d) should fail, because s^3 < 2s-1 for s>0.618.
    Then hill climbing from these models with the correct price.
(2) Mixed bound (1414) with many bits, exact closed forms, hypothesis (1384) respected in every case:
    A: component with a bits (rank a), bit-free ordinary closers e_1..e_a of weight u each.
       exact sum = w 2^-a (1+u)^a ,  eta = w s^a.
    B: ordinary object with a bits, bit-free component closers and bit-free ordinary closers for every unit vector.
       blocks: the bits give h, at least one coordinate of h closed by a component:  w 2^-a [ (1+u+e)^a - (1+u)^a ], through sums U'=max(w s^a+u, ..), eta=e.
    C: component and ordinary object on the SAME a patches.  Joint rank is a, so (1384) needs g <= s^a for the pair (this is what sharing of visits provides).
       With g=1 the hypothesis fails and the bound must fail too; with g=s^a it must hold."""
import adaptive_opt as a, random, math, sys, time
rg=random.Random(3)
B=(2,4,8); sp=sorted(a.span(B))
def model(W,s,rho,f,ws):
    return (4,B,[(1,(0,1,2),W,(0,0,0),True)]+[(1^x,(),ws[i],(),False) for i,x in enumerate(sp)],s,rho,f)
res={0:[0,0,0.,None],3:[0,0,0.,None]}
for t in range(int(sys.argv[1])):
    s=rg.uniform(.55,.97);rho=rg.uniform(.05,.95);f=10**rg.uniform(-3,-.01);W=10**rg.uniform(-2,2)
    ws=[1.]*8 if t%2 else [math.exp(rg.gauss(0,.3)) for _ in range(8)]
    M=model(W,s,rho,f,ws)
    for ctrl in res:
        v=a.evaluate(M,ctrl)
        if v is None: continue
        r=res[ctrl];r[0]+=1;r[1]+=v>1+1e-9
        if v>r[2]: r[2]=v;r[3]=(round(s,3),round(rho,3),round(f,4),round(W,3))
for c in res: print('(1)','correct price' if c==0 else 'wrong price (last object at single marks only)','models',res[c][0],'violations',res[c][1],'best ratio %.5f'%res[c][2],'at s,rho,load,W =',res[c][3],flush=True)
def mut(M):
    n,Bb,orb,s,rho,f=M;orb=list(orb);c=rg.randrange(6)
    if c==0: s=min(.99,max(.52,s+rg.gauss(0,.05)))
    elif c==1: rho=min(.99,max(.02,rho+rg.gauss(0,.1)))
    elif c==2: f=min(.995,max(.0005,f*math.exp(rg.gauss(0,.5))))
    elif c==3 and len(orb)<11: orb.append((rg.randrange(16),tuple(rg.sample(range(3),rg.choice([0,0,0,1]))),rg.expovariate(1.),tuple(rg.randrange(4) for _ in range(3)),False))
    elif c==4 and len(orb)>4: orb.pop(rg.randrange(1,len(orb)))
    else:
        i=rg.randrange(len(orb));b,ps,w,sh,rt=orb[i];orb[i]=(b,ps,w*math.exp(rg.gauss(0,.7)),sh,rt)
    return (n,Bb,orb,s,rho,f)
for ctrl in (0,3):
    t0=time.time();ev=over=0;best=0
    while time.time()-t0<float(sys.argv[2]):
        M=model(10**rg.uniform(-2,1),rg.uniform(.6,.95),rg.uniform(.05,.6),10**rg.uniform(-3,-.1),[1.]*8);v=a.evaluate(M,ctrl) or 0
        for it in range(400):
            if time.time()-t0>float(sys.argv[2]): break
            Q=mut(M);w=a.evaluate(Q,ctrl);ev+=1
            if w is None: continue
            over+=w>1+1e-9;best=max(best,w)
            if w>v or rg.random()<math.exp((w-v)*200): M,v=Q,w
        a.minimal.cache_clear()
    print('(1) climbing from structured models','correct price' if ctrl==0 else 'wrong price','evaluations',ev,'violations',over,'best ratio %.5f'%best,flush=True)
top={'A':0,'B':0,'C g=1':0,'C g=s^a':0};cnt=0;arg={}
def bd(U,e,lam): return e/(1-(U+e)/lam)**2
for bits in range(1,41):
    for i in range(1,100):
        s=.5+i/200;lam=2*s-1
        for j in range(1,30):
            tot=lam*j/30
            for k in range(1,12):
                e=tot*k/12;u=tot-e;cnt+=1
                q={'A':e*(2*s)**-bits*(1+u)**bits/bd(u,e,lam)}
                # B: split the ordinary allowance u into the object with bits (discounted) and unit closers
                for m in (.1,.5,.9):
                    w=u*m/s**bits;u1=u*(1-m)
                    q['B']=max(q.get('B',0),w*2.**-bits*((1+u1+e)**bits-(1+u1)**bits)/bd(u,e,lam))
                pair=(u/s**bits)*(e/s**bits)*(1-2.**-bits)*2.**-bits
                q['C g=1']=pair/bd(u,e,lam);q['C g=s^a']=pair*s**bits/bd(u,e,lam)
                for c in q:
                    if q[c]>top[c]: top[c]=q[c];arg[c]=(bits,round(s,3),round(u,4),round(e,4))
print('(2) cases',cnt)
for c in top: print('   ',c,'largest exact sum / bound (1414): %.5g'%top[c],arg[c])
