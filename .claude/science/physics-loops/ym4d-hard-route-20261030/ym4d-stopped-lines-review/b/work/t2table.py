import re,math
rows={}
for l in open('work/t2/fub.out',encoding='utf-8'):
    m=re.match(r'D=4 P=(\d+) T=(\d+) (torus|slab)\s+beta=([\d.]+)\s+logR fwd\s+(\S+) \+- (\S+)\s+bwd\s+(\S+) \+- (\S+)',l)
    if m:
        P,T,kind,b,f,ef,w,ew=m.groups()
        rows[(int(P),float(b),kind)]=tuple(map(float,(f,ef,w,ew)))
keys=sorted({(p,b) for p,b,_ in rows})
def comb(v):
    f,ef,w,ew=v; m=(f+w)/2; stat=0.5*math.hypot(ef,ew); half=abs(f-w)/2
    return m,max(stat,half)
out=['| P | beta | log R torus | log R slab | difference | R torus / R slab |','|---|---|---|---|---|---|']
for p,b in keys:
    t=rows.get((p,b,'torus')); s=rows.get((p,b,'slab'))
    if not(t and s): continue
    mt,et=comb(t); ms,es=comb(s); d=mt-ms; e=math.hypot(et,es)
    r=('about %.3g'%math.exp(d))
    out.append('| %d | %.2f | %.3f +- %.3f | %.3f +- %.3f | %.3f +- %.3f | %s |'%(p,b,mt,et,ms,es,d,e,r))
print('\n'.join(out))
