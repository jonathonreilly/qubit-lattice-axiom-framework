# GUIDE: size of the T vs T~ cutoff loss under the surrogate beta <= 0.38 log D (valid only for late k).
import math
from scipy import stats
lines=[]
for L in [13, 15]:
    for k in range(1, 6):
        D = 8 * L**k; lD = math.log(D); q = math.ceil(math.log(D + 1)**2); beta = 0.38 * lD
        pq_exact = stats.poisson.sf(q, 2*beta); pq_bound = (2*math.e*beta/(q+1))**(q+1)
        m = 3 * D**3
        eps = 2*m*pq_bound
        eta = 4*D*eps*math.exp(1/D)
        lines.append(f"L={L} k={k} D={D} q0={q} beta<={beta:.2f} p_q={pq_exact:.2e} (Markov bound {pq_bound:.2e}) eps<={eps:.2e} eta<={eta:.2e}")
print("\n".join(lines)); open("cutoffloss.out","w").write("\n".join(lines)+"\n")
