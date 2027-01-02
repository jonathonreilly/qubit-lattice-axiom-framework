import numpy as np
from column import mats
for b in [16.0, 20.0, 24.0, 28.0, 32.0, 48.0, 64.0]:
    a, Ds, Dv = mats(b, 120)
    absa = a[1]**4*(1+a[2])
    out = []
    for k in [1,2,3,4,5,6,8,10,12,16]:
        out.append("%d:%.3f" % (k, np.linalg.eigvalsh(Dv[:k,:k]).max()/absa))
    print(b, " ".join(out))
