import sys,numpy as np,time
sys.path.insert(0,'work/tests/path')
from oneloop import C
def even(x): n=int(np.ceil(x)); return n+n%2
ex=float(sys.argv[2]) if len(sys.argv)>2 else 9.0
ms=[float(x) for x in sys.argv[1].split(',')]
us=[float(x) for x in sys.argv[3].split(',')]
t=time.time()
base={}
for m in ms:
    n=even(ex/m); base[m]=C(0.0,m,n,n,0.1*m)[0]
    print("m %.3f C_iso %.6f  N %d  time %.0f"%(m,base[m],n,time.time()-t),flush=True)
for u in us:
    r=[]
    for m in ms:
        np_=even(ex/m*np.exp(u/4)); nt=even(max(ex/m*np.exp(-u/4),8))
        c=C(u,m,np_,nt,0.1*m*np.exp(-u/4))[0]
        r.append(c-base[m])
    a,b=r[-2],r[-1]; m1,m2=ms[-2],ms[-1]
    ext=(b*m1**2-a*m2**2)/(m1**2-m2**2)
    print("u %.2f  c(u;m) %s  extrapolated %.5f  2.692*c %.4f  time %.0f"%(u," ".join("%.5f"%x for x in r),ext,2.692*ext,time.time()-t),flush=True)
