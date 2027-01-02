import runpy, numpy as np, re
src=open("work/pass3/P3/t8_gauss.py",encoding="utf-8").read().split("def F(s")[0]
ns={}; exec(src,ns)
H=ns["build"](2,0.0)
print(H.shape, abs(H-H.T).max(), np.isfinite(H).all())
w=np.linalg.eigvalsh(H); print(w[:12], w[-3:])
print(np.linalg.slogdet(H))
