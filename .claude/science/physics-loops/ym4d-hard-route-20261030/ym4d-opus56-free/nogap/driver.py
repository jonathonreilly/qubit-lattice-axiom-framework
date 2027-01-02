import subprocess,os,sys,time
OUT='scratch/pdata.txt'
def frange(a,b,h):
    n=int(round((b-a)/h)); return [round(a+i*h,4) for i in range(n+1)]
jobs=[]
def scan(G,r,betas,nm,nt): 
    for b in betas: jobs.append((G,r,b,nm,nt))
scan(1,2,frange(.5,1.6,.05),60000,2000)
scan(1,4,frange(.8,1.5,.05)+[.975,1.025,.9875,1.0125],20000,2000)
scan(2,2,frange(1.0,3.2,.1),60000,1000)
scan(2,4,frange(1.9,2.9,.05),30000,1000)
scan(2,3,frange(1.6,3.0,.1)+frange(1.95,2.45,.1),40000,1000)
scan(1,3,frange(.7,1.5,.05)+[.975,1.025],40000,2000)
scan(2,6,frange(2.15,2.8,.05),12000,1000)
scan(2,8,frange(2.25,2.7,.05),8000,1000)
done=set()
if os.path.exists(OUT):
    for l in open(OUT):
        w=l.split(); done.add((int(w[0]),int(w[1]),float(w[2])))
for k,(G,r,b,nm,nt) in enumerate(jobs):
    if (G,r,b) in done: continue
    res=[]
    for box,T in ((0,r),(1,2*r)):
        o=subprocess.run(['nice','-n','15','./scratch/mc',str(G),str(T),str(2*r),str(b),str(nt),str(nm),'1',str(1000*k+17*box+3)],capture_output=True,text=True).stdout.split()
        res+=o
    with open(OUT,'a') as f: f.write(' '.join([str(G),str(r),str(b)]+res)+'\n')
