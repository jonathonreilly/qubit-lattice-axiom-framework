import math,sys
rows=[l.split() for l in open(sys.argv[1]) if l[0].isdigit()]
D=int(sys.argv[2]); d={}
for r in rows:
    d[(int(r[0]),float(r[1]),float(r[2]))]=(float(r[9]),float(r[10]),float(r[3]),float(r[5]))
print(" beta    u    dPhi/du     err     (0,1) part  (2,3) part")
for (L,b,u),v in d.items():
    if L!=D or (2*D,b,u) not in d: continue
    w=d[(2*D,b,u)]; f=16*L**4*b
    print("%5.1f %5.2f %10.2f %7.2f  %10.2f %10.2f"%(b,u,f*(v[0]-w[0]),f*math.hypot(v[1],w[1]),f*math.exp(u)*(v[2]-w[2]),-f*math.exp(-u)*(v[3]-w[3])))
