# EP251. The endpoints cannot be discarded in the two-circle comparison

28 December 2026 UTC. Correction to the binary example in [GH250 §6](gauge250.md). This concerns the controls only. The Wilson tilt there is bounded at each cutoff.

For a sign with transition probability $p=(1-r)/2$, $r=e^{-g/m}$, write $q=1-p$, $a=(1+r^{n-1})/2$, $b=1-a$. The two open arcs have transition matrices with diagonal $a$ and off-diagonal $b$. Let $H(t)$ use the separate closing weight to power $1-t$ and crossed closing weight to power $t$. At $0<p\le1/2$,
$$
 H(t)=C+2a^2 q^{2(1-t)} p^{2t}+2b^2p^{2(1-t)}q^{2t},            \tag{1}
$$
where $C$ is independent of $t$. A change requires both pairs of endpoints to have opposite signs within the pair. There are two aligned and two reversed assignments. The two constant paths with the same sign give $C\ge2a^2q^2\ge1/8$. Thus for $\ell=\log(q/p)$ and $0\le d\le t\le1-d$,
$$
 |(\log H)'(t)|\le 64\ell e^{-2d\ell}.
$$
For the exactly static sign $p=0$ one has $H(0)=4$, $H(t)=2$ for $0<t\le1$. The ordinary derivative integral then loses the entire $\log2$ jump. Recover the jump by integrating **before** passing to $p=0$ or by accounting separately for the support change. Formula (7) of GH250 is unaffected.

Even strictly positive weights can lose the whole discriminating signal in the interior. Take the independent modes of GH250 §5 with $L=\lceil(\log m)^2\rceil$, $n/m\sim C_*\log L$, $C_*>3$, and $g_j=2\pi |j|/L$ on $0<|j|_\infty\le L$. With $g_j$ or $1+g_j$, uniformly $\ell_j=\log m+O(\log\log m)$. Put $d=(\log\log m)^2/\log m$. Adding (1)'s derivative bounds shows that on $[d,1-d]$ even the sum of the **absolute** derivatives tends uniformly to zero. But
$$
 \log[H(0)/H(1)]=\sum_j [2\log(1+r_j^n)-\log(1+r_j^{2n})]
$$
for the product law. The cube $0<|j|_\infty\le cL/\log L$ gives a lower of order $(L/\log L)^3$ for the massless case. The massive upper is $O(L^{3-C_*+o(1)})$. The endpoint layers can therefore carry the entire distinction, including for the paired derivative at $t$ and $1-t$. An extra sign with $g=1/m$ still has bounded log cost and retention $e^{-k/m^2}$ at any wait followed by $k$ steps.

**Decision.** Retain the endpoints, allowing a mesh depending on the cutoff. A middle-interval estimate alone fails even on the positive comparison family. Next bound the full signed difference on the actual Wilson model, with common direction rows. This is a control calculation, without a spectral or matching conclusion for Wilson. [Exact finite checks](endpoint251.py), same family only.
