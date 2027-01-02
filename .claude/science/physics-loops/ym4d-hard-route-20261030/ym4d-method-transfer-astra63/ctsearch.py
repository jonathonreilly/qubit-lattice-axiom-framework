"""Small PSD cone feasibility searches for guidance only."""
from ctbasis import *
from scipy.optimize import minimize, linprog
from scipy.linalg import svd
import sys
import time
class Task:
    def __init__(self,F,Elist,lim=40,mode='first',give=False):
        self.F=F
        n,_,nf=F.shape
        self.n=n-1
        items=[];idx=[]
        for t in range(lim+1):
            for d in range(min(t,4)+1):
                red=reduction(t,d)
                if red is None:continue
                for e in Elist:
                    if e+1e-8<t+1:continue
                    if mode=='prim' and abs(e-t-1)<1e-6 and t>0 and t!=d:continue
                    if mode=='scalar' and e<2:continue
                    div=(1+e/10)**self.n
                    if mode=='weight':div=(1+e/8)**self.n*(1+t/2)
                    vals=(e**np.arange(n))/div
                    if mode=='single' and not t==2 and e<4:continue
                    items.append((t,d,e,vals,red))
        # Pad, using trace weighting over 2J+1. 
        m=max(q[-1].shape[0] for q in items)
        self.m=m
        self.data=items
        C=np.zeros((len(items),m,m,nf))
        self.eye=np.zeros(C.shape[:-1])
        for k,(t,d,e,vals,red) in enumerate(items):
            b=red.shape[0]
            wt=np.einsum('ijr,r->ij',red,np.trace(M,axis1=1,axis2=2))
            inv=1/np.sqrt(np.diag(wt))
            coeff=np.einsum('n,nrf->rf',vals,F,optimize=True)
            C[k,:b,:b]=np.einsum('ir,rj->ij',red.reshape(-1,len(M)),coeff).reshape(b,b,-1)*inv[:,None,None]*inv[None,:,None]
            self.eye[k,:b,:b]=np.eye(b)
        C=C.reshape(-1,nf)
        # Two-pass whitening by QR and SVD of the small R. 
        R=np.linalg.qr(C,mode='r')
        U,d,V=np.linalg.svd(R,full_matrices=False)
        mask=d>2e-10*d[0]
        x=(V[mask].T/d[mask])*np.sqrt(len(items))
        self.x=x
        self.vac=F[0,0]@x
        self.C=C@x
        if give:print('load',len(items),m,'variables',nf,'rank',len(self.vac),'sv',d[0],d[mask][-1],flush=True)
        self.g=np.zeros(len(self.vac))
    def mats(self,z):
        return (self.C@z).reshape(self.eye.shape)
    def fg(self,z):
        G=self.mats(z)-self.eye
        val,vec=np.linalg.eigh(G)
        neg=np.minimum(val,0.)
        r=(vec*neg[:,None,:])@vec.transpose(0,2,1)
        g=r.ravel()@self.C
        self.g=g
        return np.sum(neg**2)/2,g
    def show(self,z):
        G=self.mats(z)
        a=np.array([np.linalg.eigvalsh(g[:r.shape[0],:r.shape[0]])[0] for g,(_,_,_,_,r) in zip(G,self.data)])
        k=a.argmin()
        print('norm, vacuum, worst, below 0',round(np.linalg.norm(z),5),round(self.vac@z,4),self.data[k][:3],a.min(),sum(a<=0),flush=True)
        x=np.argsort(a)
        print('worst',[(self.data[k][:3],round(a[k],5)) for k in x[:10]],flush=True)
    def opt(self,it=450):
        z=np.zeros(len(self.vac))
        for k in range(2):
            t0=time.monotonic()
            res=minimize(self.fg,z,method='L-BFGS-B',jac=True,options={'gtol':1.e-9,'ftol':1.e-14,'maxiter':it,'maxcor':35})
            print(res.message,res.nit,res.fun,np.linalg.norm(self.g),'s',time.monotonic()-t0,flush=True)
            self.show(res.x)
            z=res.x
            if res.fun<.1:break
        return z
    def lp(self,loop=35):
        # separating feasibility lower bound for directions from nonpositive eigenvalues
        k,j,_=np.where(self.eye>0)
        A=self.C.reshape(*self.eye.shape,-1)
        cuts=A[k,j,j].copy()
        nf=A.shape[-1]
        for step in range(loop):
            res=linprog(np.zeros(nf),-cuts,-np.ones(len(cuts)),method='highs-ds',
                bounds=(None,None),options={'threads':1,'parallel':False})
            if not res.success:
                print('LP ended',res.message,step,len(cuts),flush=True)
                return None
            z=res.x
            G=self.mats(z)
            val,vec=np.linalg.eigh(G-self.eye)
            print('separation',step,len(cuts),val.min(),np.linalg.norm(z),flush=True)
            if val.min()>-.8:
                self.show(z)
                return z
            q,w=np.where(val<-.5)
            v=vec[q,:,w]
            cuts=np.vstack([cuts,np.einsum('ki,kijf,kj->kf',v,A[q],v)])
        self.show(z)
        return z
if __name__=='__main__':
    n,ang,cons,grid=map(int,sys.argv[1:5])
    profile=sys.argv[5]
    method=sys.argv[6]
    F=feature(n,ang,cons)
    E=[1+i/grid for i in range(7*grid)]+list(range(8,14))+[15,18,22,28,40,70,150,1000]
    t=Task(F,E,lim=21,mode=profile,give=True)
    z=t.opt() if method=='opt' else t.lp()
    if z is not None:np.save(str(__file__)[:-3]+''.join(sys.argv[1:])+'.npy',np.einsum('nrf,f->nr',F,t.x@z))
