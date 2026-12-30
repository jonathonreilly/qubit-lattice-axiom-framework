# QA299. A deterministic slab with a retained reference, and a Wilson control

30 December 2026 UTC. On [ST227 (2)](tilt227.md) and the finite disclosure calculation of [ED299 §§2,4,6,9](disclose299.md). [Exact controls](slab299.py) and [source tests](sources299.md). This gives a uniform **operator** bound in place of IR299's pointwise pin comparison. It also tests this bound at a scaling where the full finite-complement physical edge collapses.

## 1. Free temporal extent

Use [FE299 §1](fixed299.md)'s ordinary isotropic Wilson SU(2) setup. Here use Haar row space, $R=T/\|T\|$ before vacuum conjugation. For any integer $M\ge2$, choose $k\ge1$ distinct strictly interior time rows. Observe all spatial links there, optionally including any temporal links between adjacent selected rows. The graph is specified before sampling. Write $W=kV$, $B=W\rho^4$, and take $\beta\to\infty$, $\beta=O(\log s)$, $8\mid s$, $B\le\beta^2$. One CH298 display per observed raw link uses at most $8qW$ auxiliary Haar matrices and $2^{4qW}$ bit assignments. Never expose the same link twice.

For endpoints $x,y$ let $p_{xy}(D)$ be the density of the displays relative to independent reference arrays $dD$ under the *actual* normalized bridge. Use a single explicit normalized proposal density $w(D)$ from ED299 §9 retaining every completed observed plaquette, with a fixed disclosure order. Define
$$
 K_D(x,y)=R^M(x,y)p_{xy}(D),\qquad
 J(x,y)=\int |K_D(x,y)-w(D)R^M(x,y)|\,dD .
$$
Then
$$
 \boxed{\qquad
 \|J\|_{2\to2}\le C(\sqrt B/\beta+W^{-2}).
 \qquad}                                                        \tag{1}
$$
This includes a **single specified** interior row, even at $M=2$. No $1/k$ boundary term survives in this norm. At $B=o(\beta^2)$ the estimate vanishes.

For any measurable contractions $A_D$ on a finite-dimensional auxiliary Hilbert space, with arbitrary dimension,
$$
 \left\|\int (K_D-w(D)R^M)\otimes A_D\,dD\right\|
      \le\|J\| .
$$
Indeed pair arbitrary vector-valued unit functions and take their pointwise lengths. For a symmetric observation at the middle row of an even slab, $K_D$ is a positive operator, by the two equal halves with a positive middle integration. In this case (1) bounds the trace-norm error of the joint classical record and an arbitrary retained quantum reference, by duality against the $A_D$. The output is unnormalized, with total effect $R^M$. For inputs supported on $R^M\ge b>0$ the normalized error is at most $\|J\|/b$. This covers every late normalized state there, with no lower initial weight. We do not place the operator norm inside the array integral or take a uniform conditional bound at individual rare pairs $x,y$.

## 2. Keep the conditional action bill until the last step

Let $S$ be the sum of $d_p^2$ on fully observed plaquettes and write $E_{xy}$ for expectation under the bridge. With natural logarithms,
$$
 D_{\rm KL}(p_{xy}\Vert w)
     \le C\rho^4(E_{xy}S+W\beta^{-20})+C W^{-4}.                    \tag{2}
$$
This is the calculation of ED299 §6 **before** replacing the raw squared deficits by an average. The pin-dependent normalization is included in $p_{xy}$. Every selected vertex is an interior vertex with a free gauge. At a candidate edge keep the bounded list of previous edges within line-graph distance five, conditioning on the others. The conditional density on the list and candidate is bounded by $[C(1+\beta)^{3/2}]^{O(1)}$ by the six incident weights. In the difference of the joint and previous display densities, small supports using the candidate lose all trees by the free gauges. The fundamental completed square coefficient is $2-2E_{xy}(d_p\mid\text{far})$. There are no other four-cycles for large $s$ with time open. ED299 (4) bounds the squared remainder by $C\rho^4\beta^{-20}$ since $q\ge c\log W$. The smaller proposal cutoff of ED299 §9 agrees on good edges, where division by the previous local density costs at most two. Thus conditional chi-square costs at most
$C\rho^4(\beta^{-20}+\sum_p E_{xy}(d_p^2\mid\text{far}))$
after integrating the local list, plus a bad-display error smaller than $W^{-6}$ by ED299 §2 and the single-edge density upper. Here the sum uses squares completed at this step. Average over the actual far displays, sum conditional relative entropies and use each square once. This proves (2) without bounding the endpoint-dependent action.

Define the positive-entry kernel $L(x,y)=R^M(x,y) E_{xy} S$. We claim
$$
                   \|L\|\le CW/\beta^2 .                           \tag{3}
$$
Repeat the slab alternating with its reflection in $\operatorname{Tr}(LL^*)^n$, taking $n$ divisible by four. This equals $\operatorname{Tr}R^{2Mn}$ times the ordinary thermal expectation of the product of the $2n$ corresponding sums $S_i$. Both spatial halves and all time integrations are restored. All marked faces are distinct across copies since the selected vertices are strictly interior. The arithmetic-geometric mean bound on this product is $(S_{\rm tot}/(2n))^{2n}$.

For $a\in(0,2]$ let $n_a$ count the marked deficits at least $a$. For every subset of $j$ marks, ST227 (2) bounds the probability of all exceeding $a$ by $e^{Cj-j\beta a/2}$. Expand the product in $E e^{\beta a n_a/4}$ to bound its log by $CnW e^{-\beta a/4}$. On an event of probability $e^{-u}$, conditional Jensen then bounds the conditional mean of $n_a$ by $4(u+CnW e^{-\beta a/4})/(\beta a)$. Integrate with weight $2a$ to obtain conditional mean of $S_{\rm tot}$ at most
$C(nW/\beta^2+u/\beta)$.
Applying this to upper tails gives the exponential tail with that threshold and probability at most $e^{-u}$ (increase $C$ if necessary). Therefore
$$
 \|S_{\rm tot}\|_{2n}\le C(nW/\beta^2+2n/\beta)
$$
by the exponential moments in the sense of ordinary powers, using $((2n)!)^{1/(2n)}\le2n$. Take the $2n$ root of the trace and let $n\to\infty$ first at each fixed slab. The normalized ordinary trace contributes a factor tending to one, and $W\gg\beta$. This proves (3).

By (2)–(3) the kernel $R^M(x,y) D_{\rm KL}(p_{xy}\Vert w)$ has norm at most $C(B/\beta^2+W^{-4})$ by domination on nonnegative functions. For (1) use $\int|p-w|\le2\sqrt{D_{\rm KL}(p\Vert w)}$ by square-root Cauchy and $-\log t\ge1-t$. Apply Cauchy under the finite measure $u(x)R^M(x,y)v(y)\,dx\,dy$ for nonnegative unit $u,v$. Its mass is at most one. This proof uses replication to remove the pin cost, without treating dependent rows as independent draws.

## 3. A collapsing Wilson comparison

Assume [PS221b](matching221_power.md) with [PS221 (1)–(3)](matching221.md) on stationary local limits. Set $\beta_m=m^{16}$, $M\sim A m$ even, $A>0$. At each fixed large $\beta$ take stationary time first and any local limit of periodic cubes through multiples of eight. With $r=\lfloor\beta^{1/8}\rfloor$, the return after subtracting all invariants in PS221 (3) forces spectral support reaching at least $e^{-K/r}$ from below one. Otherwise a strictly smaller upper endpoint would contradict the lower for arbitrarily large lags. On each finite cube the centered three-row observable has its measure on the complement of the simple Perron vector. Its measures converge weakly along the local subsequence by convergence of every moment on $[0,1]$, including the total mass. Hence one can choose arbitrarily large $s\ge e^\beta$ with a centered eigenratio $\lambda\ge e^{-2K/r}$. Along this diagonal $\lambda^M\to1$ and the physical lower edge on the finite complement is at most $2Km/r\to0$. No conclusion about a nonzero matched limiting weight is needed.

Choose $q=\lceil\log W/(4\log(8/5))\rceil$. Then (1) tends to zero for **every** chosen slab in this comparison, including the fixed midpoint with an arbitrary retained reference. In contrast the ordinary purity at this same side and period has limsup at most $1/2$ by the upper bound $1/(1+\lambda^M)$, since purity is at most the largest thermal probability. The statement concerns failure of a uniform contraction along this diagonal. The side is not the seed cube of [OR263](orbit263.md). The clock differs from logarithmic running. No collapse on the intended tuning follows. For a single extra mode with a positive fixed physical mass the same purity tends to one as the physical period increases, while a hidden near-static factor again costs close to a half.

**Decision.** Retire any inference from (1) alone to a uniform physical edge. Even the supplied interaction can pass at a clock with vanishing edge. The absolute signed heat bound or a positive lower on the full [FE299](fixed299.md) posterior spread on logarithmic running is still required. The total interacting construction and limiting vacuum remain open. Same-family work only.
