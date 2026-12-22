"""One-body check for part w2-tick: three dimensions, spin 1/2, chains as in part w2-nn. Needs numpy. A guide, not a proof.
Tick u(p) = palindromic product of exp(-i tau h_a), a = on-site part, then one layer per direction. h_tau = i log(u)/tau.
Prints: size of h_tau - h; light band at p = 0; scalar part; oddness; velocity matrix; light amplitude on a filtered leg (R = 2)
before and after the O(tau^2) correction by unfiltered copies. Two comparisons: a non-palindromic order (in this toy the light band
survives it, so the toy does not show that the palindrome is needed), and a broken mirror symmetry (control: must move the band)."""
import numpy as np
I2=np.eye(2); S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
EPS=.3; DEL=6.
F=['l']; L=[]                                   # fields; links (b, a, source, constant, {(axis,sign):coefficient})
def link(a,src,c0,hop): F.append(a); F.append('b'+a); L.append(('b'+a,a,src,c0,hop))
link('c0','l',EPS,{})                           # copy "0"
for i in range(3):
    for s in (1,-1):
        link(f'r{i}{s}','l',EPS,{}); link(f'c{i}{s}',f'r{i}{s}',0,{(i,s):1.})            # copies e^{+-ip_i}
        link(f'f{i}{s}','l',EPS,{}); link(f'g{i}{s}',f'f{i}{s}',-1.,{(i,s):1.}); link(f'w{i}{s}',f'g{i}{s}',-1.,{(i,-s):1.})
for s in (1,-1):                                # copy e^{+-i(p_1+p_2)}: its two shifts sit in different layers, which then do not commute
    link(f'h{s}','l',EPS,{}); link(f'm{s}',f'h{s}',0,{(0,s):1.}); link(f'd{s}',f'm{s}',0,{(1,s):1.})
DT=np.zeros((3,3))                              # tuning matrix delta_ij: extra kinetic term -delta_ij sigma_i sin p_j
ix={f:k for k,f in enumerate(F)}; n=len(F)
BREAK=0.
def layers(p):
    H=[np.zeros((2*n,2*n),complex) for _ in range(4)]
    def add(H,a,b,m):
        A,B=2*ix[a],2*ix[b]; H[A:A+2,B:B+2]+=m; H[B:B+2,A:A+2]+=m.conj().T
    for b,a,src,c0,hop in L:
        add(H[0],b,a,DEL*I2)
        if c0: add(H[0],b,src,-DEL*c0*I2)
        for (i,s),c in hop.items(): add(H[i+1],b,src,-DEL*c*np.exp(1j*s*p[i])*I2)
    for i in range(3):                            # V_kin: on zero modes it gives -sigma_i sin p_i
        K=S[i]+sum(DT[j,i]*S[j] for j in range(3)); add(H[0],'c0',f'c{i}1',-EPS**-2*K/2j*.5); add(H[0],'c0',f'c{i}-1',EPS**-2*K/2j*.5)
    K=.5*(S[0]+S[1]); add(H[0],'c0','d1',-EPS**-2*K/2j*.5); add(H[0],'c0','d-1',EPS**-2*K/2j*.5)       # and -(sigma_1+sigma_2)/2 sin(p_1+p_2)
    if BREAK: add(H[0],'c0','d1',BREAK*I2)          # real coupling to one copy only: breaks the mirror symmetry
    return H
def ex(H,t): w,v=np.linalg.eigh(H); return (v*np.exp(-1j*t*w))@v.conj().T
def tick(p,t,pal=True):
    H=layers(p); 
    if not pal: return ex(H[0],t)@ex(H[1],t)@ex(H[2],t)@ex(H[3],t)
    half=ex(H[0],t/2)@ex(H[1],t/2)@ex(H[2],t/2); back=ex(H[2],t/2)@ex(H[1],t/2)@ex(H[0],t/2)
    return half@ex(H[3],t)@back
def log(u,t):
    w,v=np.linalg.eig(u); return v@np.diag(-np.angle(w)/t)@np.linalg.inv(v)
def light(H):                                     # polar isometry onto the two levels nearest zero, and h_eff
    H=(H+H.conj().T)/2; w,v=np.linalg.eigh(H); k=np.argsort(abs(w))[:2]; P=v[:,k]@v[:,k].conj().T
    B=P[:,:2]; g=B[:2]; e,x=np.linalg.eigh(g); A=B@(x/np.sqrt(e))@x.conj().T
    return A,A.conj().T@H@A,np.sort(abs(w))[2]
par=lambda h:(np.trace(h).real/2,np.array([np.trace(h@s).real/2 for s in S]))
q=np.array([.13,-.07,.05]); z=np.zeros(3)
H0=lambda p:sum(layers(p)); print('levels nearest zero, third:',light(H0(q))[2],' |h|:',np.linalg.norm(H0(q),2))
def slope(f): return np.array([(par(light(f(1e-4*e))[1])[1]-par(light(f(-1e-4*e))[1])[1])/2e-4 for e in np.eye(3)]).T
print('generator h: scalar %.1e  |h_eff(0)| %.1e  slope matrix'%(par(light(H0(q))[1])[0],np.linalg.norm(light(H0(z))[1])),np.round(slope(H0),5).tolist())
for pal in (True,False):
    print('PALINDROMIC' if pal else 'NOT PALINDROMIC (comparison)'); prev=None
    for t in (.04,.02,.01):
        f=lambda p:log(tick(p,t,pal),t); A,h,_=light(f(q)); _,hm,_=light(f(-q)); d=np.linalg.norm(f(q)-H0(q),2); M=slope(f)
        print(' tau=%.3f |h_tau-h|=%.2e ratio %s scalar=%.1e odd=%.1e |h_eff(0)|=%.1e |slope - slope(h)|=%.2e'%(t,d,'-' if prev is None else '%.2f'%(prev/d),
          par(h)[0],np.linalg.norm(h+hm),np.linalg.norm(light(f(z))[1]),np.abs(M-slope(H0)).max())); prev=d
BREAK=.3; f=lambda p:log(tick(p,.02),.02); print('CONTROL, mirror broken: scalar=%.4f |h_eff(0)|=%.4f'%(par(light(f(q))[1])[0],np.linalg.norm(light(f(z))[1]))); BREAK=0.
v0=-.3
for t in (.04,.02):
    for it in range(7):
        M=slope(lambda p:log(tick(p,t),t)); r=np.abs(M-v0*np.eye(3)).max()
        if it<6: DT[:]=DT-(M-v0*np.eye(3))/v0
    print('TUNING tau=%.2f: slope matrix = %.1f * identity to %.1e, delta ='%(t,v0,r),np.round(DT,4).tolist())
print('FILTERED LEG w = field w0,+1 (R = 2), palindromic tick')
for t in (.04,.02,.01):
    f=lambda p:log(tick(p,t),t); row=lambda a,p:light(f(p))[0][2*ix[a]:2*ix[a]+2]
    cop=['c0']+[f'c{i}1' for i in range(3)]; s=1e-3
    jet=lambda a:np.vstack([row(a,z)]+[(row(a,s*e)-row(a,-s*e))/(2*s) for e in np.eye(3)])     # value and first derivatives, 8 x 2
    # find 2x2 matrices C_d with jet(w + sum C_d a_d) = 0
    J=[jet(a) for a in cop]; W=jet('w01'); M=np.zeros((16,16),complex); y=-W.reshape(-1)
    for k in range(4):
        for a in range(2):
            for b in range(2):
                E=np.zeros((2,2)); E[a,b]=1; M[:,4*k+2*a+b]=np.vstack([E@J[k][2*r:2*r+2] for r in range(4)]).reshape(-1)
    C=np.linalg.solve(M,y).reshape(4,2,2); amp=lambda p,c:np.linalg.norm(row('w01',p)+(sum(C[k]@row(cop[k],p) for k in range(4)) if c else 0))
    print(' tau=%.3f |w^+A(0)| raw %.2e corrected %.1e  size of correction/tau^2 %.2f  cond %.0f'%(t,amp(z,0),amp(z,1),np.abs(C).max()/t**2,np.linalg.cond(M)),
      ' corrected |amp|/|p|^2 at p=q/2^k:',['%.3f'%(amp(q/2**k,1)/np.dot(q,q)*4**k) for k in range(5)])
rng=np.random.default_rng(1); X,Y=[(lambda m:(m+m.conj().T)/2)(rng.normal(size=(12,12))+1j*rng.normal(size=(12,12))) for _ in range(2)]
X/=np.linalg.norm(X,2); Y/=np.linalg.norm(Y,2); c=lambda a,b:a@b-b@a; prev=None; print('BCH, N = 2: |U - exp(-i tau H_F)| for random X (interaction), Y (hopping)')
for t in (.4,.2,.1,.05):
    a,b=-1j*t*X,-1j*t*Y; Z=a+b-c(a,c(a,b))/24-c(b,c(a,b))/12; HF=1j*Z/t; e=np.linalg.norm(ex(X,t/2)@ex(Y,t)@ex(X,t/2)-ex((HF+HF.conj().T)/2,t),2)
    print(' tau=%.2f error %.2e ratio %s (32 expected)'%(t,e,'-' if prev is None else '%.1f'%(prev/e))); prev=e
