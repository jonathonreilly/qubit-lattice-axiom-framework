"""Floating point tests only, see crossing-plan.md"""
from cthigher import *
from scipy.optimize import minimize
from scipy import sparse
import sys
class Tiny:
    def __init__(self,o,lim=8,s='main',base=7,show=True):
        self.o=o;F=o.F
        self.n=o.n
        now=time.monotonic()
        self.groups=[];allC=[]
        store=defaultdict(list)
        trial= list(range(lim+1))
        if s.startswith('high'):trial.extend([16,17,100000,100001])
        for t in trial:
            for d in range(min(t,4)+1):
                red=o.reduction(t,d)
                if red is None:continue
                k,a,fac,ii=red
                e=t+np.array([1.,2.,4.,8.,13.,20.,100.])
                if s=='small':e=e[[0,1,2,3,5,6]]
                if s=='prim' and d!=t:e=e[1:]
                if s=='dense':e=t+np.array([1.,1.3,1.7,2.,2.5,3.,4.,5.,6.,8.,10.,12.,16.,22.,35.,70.,220.])
                if s=='large':e=t+np.array([2.,3.,4.,8.,13.,20.,100.])
                if s=='t4':e=e[e>=4]
                if s=='box':e=1+t+np.array([0,1.,2.,3.,4.,8.,12.,18.,100.])
                if s=='few':e=e[[0,1,2,4,6]]
                if s.startswith('high'):
                    m=int(s[4:])
                    x=(1+np.cos(np.linspace(0,np.pi,m)))*.5
                    e=(t+1+base)/np.maximum(x,1.e-10)-base
                vals=e[:,None]**np.arange(o.n+1)/(1+e[:,None]/base)**o.n
                i,j=np.triu_indices(k)
                enc=np.zeros((k,k),int);enc[i,j]=np.arange(len(i))
                W=sparse.csr_matrix((fac*np.where(a[:,0]==a[:,1],1.,np.sqrt(2)),(enc[a[:,0],a[:,1]],ii)),(len(i),o.H))
                X=np.stack([W@f for f in F])
                b=(vals@X.reshape(o.n+1,-1)).reshape(len(e),len(i),-1)
                store[k].append(([(t,d,x) for x in e],b))
        cur=0
        for k,items in store.items():
            q=sum([v[0] for v in items],[])
            b=np.concatenate([v[1] for v in items])
            i,j=np.triu_indices(k)
            length=len(q)*len(i)
            self.groups.append((q,k,slice(cur,cur+length),i,j,np.where(i==j,1.,np.sqrt(.5))))
            cur+=length
            allC.append(b.reshape(length,-1))
        C=np.concatenate(allC)
        del store,allC
        R=np.linalg.qr(C,mode='r')
        v,d,V=np.linalg.svd(R,full_matrices=False)
        cut=d>d[0]*1.e-10
        self.x=V[cut].T/d[cut]
        self.C=C@self.x
        self.vac=F[0,0]@self.x
        self.count=0
        if show:print('load',C.shape,self.x.shape,'cond',d[0]/d[cut][-1],'vac',np.linalg.norm(self.vac),'setup',time.monotonic()-now,flush=True)
    def fg(self,z,report=False):
        a=self.C@z
        if report:below=[]
        r=np.empty_like(a)
        val=0.
        for reps,k,sl,i,j,s in self.groups:
            m=len(reps)
            u=np.zeros((m,k,k))
            u[:,j,i]=a[sl].reshape(m,-1)*s
            e,v=np.linalg.eigh(u,UPLO='L')
            if report:
                below.extend((float(f),t,d,float(x)) for f,(t,d,x) in zip(e[:,0],reps))
            e=np.minimum(e-1,0)
            val+=np.linalg.norm(e)**2
            r[sl]=(((v*e[:,None,:])@v.transpose(0,2,1))[:,i,j]/s).ravel()
        self.count+=1
        g=r@self.C
        self.g=g
        if report:
            print('negative',sum(x[0]<=0 for x in below),'of',len(below),'minimum',sorted(below)[:4],flush=True)
            print('limit approx',-self.vac@z,'z norm',np.linalg.norm(z),'grad',np.linalg.norm(g),flush=True)
        return .5*val,g
    def test(self,it):
        z=np.zeros(self.C.shape[1])
        now=time.monotonic()
        for k in range(4):
            res=minimize(self.fg,z,method='L-BFGS-B',jac=True,options=dict(gtol=1e-8,ftol=1e-14,maxiter=it,maxcor=38))
            z=res.x
            print('fit',res.message,res.fun,res.nit,'seconds',time.monotonic()-now,flush=True)
            self.fg(z,True)
            if res.fun<.3 or res.nit<it or np.linalg.norm(self.g)<1.e-5:break
        return z
if __name__=='__main__':
    n,c,a,lim,it=map(int,sys.argv[1:6])
    o=Higher(n,c,a)
    t=Tiny(o,lim,sys.argv[6])
    z=t.test(it)
    np.save(str(__file__)[:-3]+''.join(sys.argv[1:])+'.npy',o.F@(t.x@z))
