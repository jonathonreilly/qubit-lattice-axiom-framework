# effective mass along direction 0 from z2 output lines + "  corr" lines: connected correlator C(d)-<S>^2 of the (2,3) plaquette summed over one (0,1) slice direction
import sys,math
L=[l.rstrip("\n") for l in open(sys.argv[1])]
for i,l in enumerate(L):
    if "|" in l and l[0].isdigit():
        h=l.split("|")[0].split(); r=l.split("|")[1].split(); S=float(r[0].split("(")[0]); bi=r[2]; w2=r[3]
        c=None
        for k in range(i+1,min(i+5,len(L))):
            if L[k].strip().startswith("corr"):
                c=[float(x) for x in L[k].split()[1:]]; break
        if not c: continue
        cc=[x-S*S for x in c]
        def m(d1,d2):
            a,b=cc[d1],cc[d2]
            return math.log(a/b)/(d2-d1) if a>0 and b>0 else float("nan")
        print("Ls %s T %s bL %s bM %s bT %s  <S> %.4f  Binder %s W2 %s  m(1,3) %.3f m(2,5) %.3f m(4,8) %.3f  C(0..8): %s"%(h[0],h[1],h[2],h[3],h[4],S,bi,w2,m(1,3),m(2,5),m(4,8)," ".join("%.4f"%x for x in cc[:9])))
