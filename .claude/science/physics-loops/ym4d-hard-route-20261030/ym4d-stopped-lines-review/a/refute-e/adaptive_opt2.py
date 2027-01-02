"""As adaptive_opt.py, but models with a root offer of zero mark are excluded (no trivial singleton), so the ratio measures blocks with >=2 objects."""
import adaptive_opt as a, random, math, time, sys
def ev(M,ctrl):
    n,B,orb,s,rho,f=M
    for (b,ps,w,sh,rt) in orb:
        if rt and b in a.span([B[p] for p in ps]): return None
    return a.evaluate(M,ctrl)
secs=float(sys.argv[1])
for ctrl in (0,3):
    rg=random.Random(5);best=0;t0=time.time();over=0;n=0;bm=None
    while time.time()-t0<secs:
        M=a.rnd(rg);v=ev(M,ctrl) or 0
        for it in range(700):
            if time.time()-t0>secs: break
            Q=a.mutate(M,rg);w=ev(Q,ctrl);n+=1
            if w is None: continue
            over+=w>1+1e-9
            if w>v or rg.random()<math.exp((w-v)*200): M,v=Q,w
            if w>best: best=w;bm=Q
        a.minimal.cache_clear()
    print('ctrl',ctrl,'evaluations',n,'violations',over,'best nontrivial ratio %.6f'%best,'model',bm[0],bm[1],'s=%.3f rho=%.3f load=%.3f'%bm[3:],[(o[0],o[1],round(o[2],3),o[4]) for o in bm[2]],flush=True)
