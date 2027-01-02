import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import adaptive as a
worst=0;cnt=0
for seed in range(int(sys.argv[1]),int(sys.argv[2])):
    rho=random.Random(seed+10**6).uniform(.15,.95)
    r=a.run(seed,rho=rho)
    if r is None or r[1]==0: continue
    cnt+=1;q=r[0]/r[1]
    if q>worst: worst=q;print('seed',seed,'rho=%.2f true/price=%.4f true=%.4g price=%.4g s=%.2f gamma=%.2f'%(rho,q,*r));sys.stdout.flush()
    if q>1+1e-9: print('VIOLATION',seed,r)
print('models',cnt,'max ratio',worst)
