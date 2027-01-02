# c_1 at the distance N/2 (N odd) in a twisted box, in O(V log V) operations. Only there: <F_E^a F_B^a> = 0, so the self-energies and the Jacobian drop out of (6.19) and
#  c_1/V^2 = (1/2) sum J.P.J - (1/4) sum_p T4[Pl,Pm] + (1/4) sum_{p in E} T4[P,Pm] + (1/4) sum_{p in B} T4[P,Pl] - (1/2) sum_{p in E,p'} T3 T3' Pm P P - (1/2) sum_{p in B,p'} T3 T3' Pl P P + (1/6) sum_{p in E,p' in B} T3 T3' P P P,
#  Pl = P h_E P = sum_e phi_e phi_e^T, Pm = P h_B P = sum_m chi_m chi_m^T, phi_e = P F_e, chi_m = P F_m, J = sum_p T3[phi_e, chi_m, .] (T3, T4 = third and fourth derivatives of the plaquette deficit)
import numpy as np, itertools, sys, time
from tw2loop import h3, h4
from Tgen import Tgen
planes=list(itertools.combinations(range(4),2))
def H3(a,b,c): return h3.reshape(4,3,4,3,4,3)[:,a,:,b,:,c]
def H4(a,b): return h4.reshape(4,3,4,3,4,3,4,3)[:,a,:,a,:,b,:,b]          # indices i,l,j,m with colours a a b b
class Fast:
    def __init__(s,N,L,tw='3'):
        s.d=d=(N,)+tuple(L); s.V=int(np.prod(d)); s.dt=np.float32 if s.V>15000 else np.float64; hol=(0,1,2) if tw=='3' else (0,1,None); s.tw=tw
        s.sg=[[1.]+[1. if (hol[i] is None or hol[i]==a) else -1. for i in range(3)] for a in range(3)]        # s.sg[a][mu]: sign of colour a when it crosses the boundary in direction mu
        s.ph=[]; s.K=[]; s.K2=[]
        for a in range(3):
            K=[]; ph=1.
            for m in range(4):
                nu=0. if s.sg[a][m]>0 else .5; k=2*np.pi*(np.arange(d[m])+nu)/d[m]; sh=[1]*4; sh[m]=d[m]
                K.append((np.exp(1j*k)-1).reshape(sh)); ph=ph*np.exp(2j*np.pi*nu*np.arange(d[m])/d[m]).reshape(sh)
            s.K.append(K); s.K2.append(sum(abs(x)**2 for x in K)); s.ph.append(ph)
    def applyP(s,a,J):                       # J: (4,)+d real -> P^a J
        Jk=[np.fft.fftn(J[m]*s.ph[a].conj()) for m in range(4)]; K=s.K[a]; k2=s.K2[a]; dv=sum(K[m].conj()*Jk[m] for m in range(4))/k2
        return np.array([(np.fft.ifftn((Jk[m]-K[m]*dv)/k2)*s.ph[a]).real for m in range(4)])
    def shift(s,a,f,m):                      # f(x+m) with the twisted sign
        g=np.roll(f,-1,axis=m); i=[slice(None)]*4; i[m]=s.d[m]-1; g[tuple(i)]*=s.sg[a][m]; return g
    def shiftT(s,a,f,m):                     # transpose of shift
        g=f.copy(); i=[slice(None)]*4; i[m]=s.d[m]-1; g[tuple(i)]*=s.sg[a][m]; return np.roll(g,1,axis=m)
    def gather(s,a,A):                       # (4,)+d -> (4, 6V): local variables Y_i of all plaquettes
        o=np.empty((4,6,s.V),dtype=s.dt)
        for q,(m,n) in enumerate(planes):
            o[0,q]=A[m].ravel(); o[1,q]=s.shift(a,A[n],m).ravel(); o[2,q]=-s.shift(a,A[m],n).ravel(); o[3,q]=-A[n].ravel()
        return o.reshape(4,-1)
    def scatter(s,a,Y):                      # transpose of gather
        Y=Y.reshape(4,6,*s.d); A=np.zeros((4,)+s.d)
        for q,(m,n) in enumerate(planes):
            A[m]+=Y[0,q]-s.shiftT(a,Y[2,q],n); A[n]+=s.shiftT(a,Y[1,q],m)-Y[3,q]
        return A
    def unit(s,a,q,x,i):                     # source vector of the local variable Y_i of the plaquette (q,x), colour a
        Y=np.zeros((4,6,s.V),dtype=np.float32); Y[i,q,np.ravel_multi_index(x,s.d)]=1.; return s.scatter(a,Y.reshape(4,-1))
    def c1(s,r=(0,0,0)):          # r = space distance (0 = on the time axis)
        N=s.d[0]; tE=(N-1)//2; E=[(planes.index((0,i)),(tE,)+tuple(r)) for i in (1,2,3)]; B=[(planes.index(p),(0,0,0,0)) for p in ((1,2),(1,3),(2,3))]
        idx=lambda p:p[0]*s.V+np.ravel_multi_index(p[1],s.d); iE=[idx(p) for p in E]; iB=[idx(p) for p in B]; r={}
        perm=[(0,1,2),(1,2,0),(2,0,1),(0,2,1),(2,1,0),(1,0,2)]
        phi={}; chi={}                       # link fields of phi_e^a, chi_m^a
        for a in range(3):
            for S,D in ((E,phi),(B,chi)):
                for e,p in enumerate(S): D[e,a]=s.applyP(a,sum(s.unit(a,p[0],p[1],i) for i in range(4)))
        Yp={k:s.gather(k[1],phi[k]) for k in phi}; Yc={k:s.gather(k[1],chi[k]) for k in chi}; phi.clear(); chi.clear()
        s.FEFB=max(abs(sum(Yp[e,a][:,iB[m]])) for e in range(3) for m in range(3) for a in range(3))
        # exchange
        ex=0.; M=6*s.V; step=5000
        for a,b,c in perm:
            h=H3(a,b,c)
            for e in range(3):
                for m in range(3):
                    J=np.empty((4,M),dtype=s.dt)
                    for i0 in range(0,M,step):
                        sl=slice(i0,min(M,i0+step)); J[:,sl]=np.einsum('jkp,jp->kp',np.tensordot(h,Yp[e,a][:,sl].astype(float),(0,0)),Yc[m,b][:,sl].astype(float))
                    J=s.scatter(c,J); ex+=.5*np.sum(J*s.applyP(c,J))
        r['exchange']=ex
        # quartic (in chunks of plaquettes)
        def Q(Y,a,sl): y=[Y[e,a][:,sl].astype(float) for e in range(3)]; return sum(z[:,None]*z[None] for z in y).reshape(16,-1)
        ct=0.; M=6*s.V; step=5000
        for i0 in range(0,M,step):
            sl=slice(i0,min(M,i0+step)); Ql=[Q(Yp,a,sl) for a in range(3)]; Qm=[Q(Yc,a,sl) for a in range(3)]
            ct-=.25*sum(np.sum(H4(a,b).reshape(16,16)*(Ql[a]@Qm[b].T)) for a in range(3) for b in range(3))
        r['contact']=ct; QlB=[[Q(Yp,a,slice(i,i+1)).reshape(4,4) for i in iB] for a in range(3)]; QmE=[[Q(Yc,a,slice(i,i+1)).reshape(4,4) for i in iE] for a in range(3)]
        # terms with the non-linear parts of E or of B
        e4=0.; tri=0.; PEB=np.zeros((3,3,3,4,4))   # PEB[a][e][m][i][j] = <Y_i(p_e) Y_j(p_m)>
        for S,Y2,Q2,own in ((E,Yc,QmE,'E'),(B,Yp,QlB,'B')):
            for e,p in enumerate(S):
                loc=idx(p); YP=np.empty((3,4,4,6*s.V),dtype=s.dt)
                for a in range(3):
                    for i in range(4): YP[a,i]=s.gather(a,s.applyP(a,s.unit(a,p[0],p[1],i)))

                for a in range(3):
                    P0=YP[a][:,:,loc]
                    for b in range(3): e4+=.25*np.einsum('iljm,il,jm->',H4(a,b),P0,Q2[b][e])
                    if own=='E':
                        for m in range(3): PEB[a,e,m]=YP[a][:,:,iB[m]]
                for a,b,c in perm:
                    h=H3(a,b,c)
                    for m in range(3):
                        y=Y2[m,a]; C=np.einsum('ijk,i->jk',h,y[:,loc].astype(float))
                        for i0 in range(0,M,step):
                            sl=slice(i0,min(M,i0+step)); W=np.tensordot(h,y[:,sl].astype(float),(0,0)); yb=YP[b][:,:,sl].astype(float); Z=np.tensordot(C,YP[c][:,:,sl].astype(float),(1,0)); tri-=.5*np.einsum('jmp,mnp,jnp->',yb,W,Z,optimize=['einsum_path',(0,1),(0,1)])
                del YP
        r['E4,B4']=e4; r['E3S3,S3B3']=tri
        sun=0.
        for a,b,c in perm:
            h=H3(a,b,c)
            for e in range(3):
                for m in range(3): sun+=np.einsum('ijk,lmn,il,jm,kn->',h,h,PEB[a,e,m],PEB[b,e,m],PEB[c,e,m],optimize=True)/6
        r['E3B3']=sun
        s.r={k:v*s.V**2 for k,v in r.items()}; return sum(s.r.values())
if __name__=='__main__':
    if len(sys.argv)<2:
        ref=[((3,1,1,1),'3',.05926384),((5,1,1,1),'3',.00325300),((3,2,2,2),'3',3.81653631),((5,2,2,2),'3',.42058932),((3,3,3,3),'3',49.87949387),((3,2,1,1),'3',.25838026),((5,2,3,4),'3',4.885291093171),((3,1,1,2),'1',.32003409),((3,2,1,3),'1',2.70067253),((9,2,4,2),'1',.2220012563715)]
        for d,tw,v in ref:
            f=Fast(d[0],d[1:],tw); c=f.c1(); print(d,tw,'%.10g'%c,'reference %.10g'%v,'<F_E F_B> %.0e'%f.FEFB,{k:round(x,6) for k,x in f.r.items()},flush=True)
    else:
        d=tuple(int(x) for x in sys.argv[1:5]); tw=sys.argv[5] if len(sys.argv)>5 else '3'; t=time.time(); f=Fast(d[0],d[1:],tw); c=f.c1(); T=Tgen(d[0],d[1:],tw)[0]
        print('%dx%dx%dx%d tw%s c1=%.8g T=%.8g c1/T=%.5f'%(*d,tw,c,T,c/T),' parts/T:',' '.join('%s %+.4f'%(k,x/T) for k,x in f.r.items()),'(%.0f s)'%(time.time()-t),flush=True)
