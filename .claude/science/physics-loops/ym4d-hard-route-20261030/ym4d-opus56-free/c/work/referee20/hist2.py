# running means of histories; usage hist2.py block files...
import sys
B=int(sys.argv[1])
for fn in sys.argv[2:]:
    v=[]
    for l in open(fn):
        if l[0]=="#": continue
        p=l.split(); v.append(float(p[2] if p[0]=="T" else p[0]))
    print(fn.split("/")[-1],len(v)," ".join("%.4f"%(sum(v[i:i+B])/len(v[i:i+B])) for i in range(0,len(v),B)))
