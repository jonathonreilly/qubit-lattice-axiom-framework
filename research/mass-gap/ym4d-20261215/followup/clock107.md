# CT107. A finite-energy Wilson mode survives the full column scan

20 December 2026 UTC. OpenAI Codex. Working argument on [IC106 §§1–3](tensor106.md), [TC105 §1](tensor105.md) and [PS105 §1](period105.md). [Search and choice](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round107.md). Independent verification open.

## 1. The proposed lower bound is incompatible with a surviving state

Use the infinite stationary Wilson path of IC106, at each finite spatial side $n\ge8$ and coupling first. Write $X_t$ for spatial row $t$, $\pi$ for its law and $0\le P\le I$ for its physical one-step transition. Take $s\ge1$ complete spatial moves on **one** path, starting at stationarity. Each redraws the entire time columns over a spatial set $D$ given the rest, with no two edges of $D$ on a common face. Use the actual new exterior at every move. Allow finite interspersed posterior redraws of temporal links alone. Fix the schedule in advance or randomize it independently. Write
$$
 d(f)=\langle f,(I-P)f\rangle,\qquad
 D_s(f)=\tfrac12 E(f(X_0^{\rm last})-f(X_0^{\rm first}))^2 .
$$
Thus $\delta_s$ in IC106 (6) is the infimum of $D_s$ over centered real unit row tests. There is no change to the physical coupling or spatial weight.

For $b,\xi$ of IC106 §1, $\beta$ sufficiently large and any integer $k\ge1$ with
$T=kb+1$, $\epsilon=3n^3\xi^k\le1/16$, every real $f\in L^2(\pi)$ satisfies
$$
 \boxed{D_s(f)\le C\sqrt{s}\left(Td(f)+\epsilon\|f\|^2\right).}       \tag{1}
$$
In particular let $\beta,j\to\infty$, $\log(nj)=O(\beta)$ and $j/\log\beta\to\infty$. Choose $k=\lceil\log(3n^3 j^2)/\log(1/\xi)\rceil$. For each fixed $H>0$,
$$
 \sup_{\|f\|=1,\ d(f)\le H/j} D_s(f)
       \le C_H\sqrt{s}\,(\log\beta)/j .                              \tag{2}
$$
Here the constant may depend also on the bound on $\log(nj)/\beta$. This tends to zero for **every** $s=o((j/\log\beta)^2)$, including the proposed $O(j/\log\beta)$. It applies simultaneously to every unit vector of the band $[e^{-H/j},1]$ of $P$, including normalized outputs of waits in that band. No lower bound on the mass of a supporting event enters.

More explicitly, along these sizes let $r=\|P|_{1^\perp}\|$. A uniform positive scan margin in this range of $s$ would force $r^j\to0$. Otherwise on a subsequence $r^j\ge c>0$, so the top centered eigenfunction has $d=1-r\le(-\log c)/j$ and contradicts (2). The positive top is attained by compactness at fixed cutoff. This already applies if two centered unit row readings at lag $j$ have an absolute pairing bounded below. It also applies if there is a nonzero centered Hilbert vector recovered by row representatives with bounded norms and with its translated inner product converging at $aj\to D_0>0$ to that of a strongly continuous positive-energy transfer $e^{-D_0 H_{\rm phys}}$. That inner product is strictly positive by the spectral integral. These are explicit survival conditions, not a claim of matching. In particular a matched **massive** mode defeats the same test as a gapless mode. This disproves the proposed scan lower bound in conjunction with such survival. It leaves the actual physical margin $1-r^j$ undecided.

## 2. A summable estimate with two arbitrary endpoint weights

For one prescribed $D$ let $\mathcal F$ denote its full retained history. Write $g_t=g(X_t)$ and
$$
 V(g)=E\operatorname{Var}(g_0\mid\mathcal F),\qquad
 C_u(g)=E\operatorname{Cov}(g_0,g_u\mid\mathcal F).
$$
By IC106 (1), $V(g)\le(5/3)T d(g)+\epsilon\|g\|^2$. We need a summable upper on $C_u$, since within a single update the redraws at different times are dependent. First take $g\ge0$.

In the $u-1$ internal sites of a gap $u\ge1$ place $l=\lfloor(u-1)/(kb)\rfloor$ consecutive groups of $k$ length-$b$ blocks. For any fixed column and any $p$ specified groups, the event that every block in those groups fails the IC106 §2 test in this column obeys
$$
 E[|F(X_0)G(X_u)|\,\mathbf1_{\rm failures}]
           \le (\xi^k)^p\|F\|\,\|G\| .                              \tag{3}
$$
This uses the proof of IC106 (5) with gaps allowed. The $kp$ disjoint blocks each supply a distinct internal plaquette with cost $h>1/1250$, at most $5b$ choices per block. Weaken that coupling by $\beta/12$, on both adjoining transfers for a spatial face. The sum of the counts of weakened faces over steps is at most $2kp$, and the unmarked steps have normalized operator norm one. The repeated-step norm estimate there gives the total factor $(5b\exp(62/3-\beta/15000))^{kp}$ with the actual vacuum factors at both ends. The event tested is exterior measurable even though these witnesses use the true path.

For $l\ge1$ declare an exterior exceptional if some column fails in all blocks of at least $\lceil l/2\rceil$ groups. By (3), in the pairing with $g_0g_u$ the cost is at most
$$
 |D|2^l(\xi^k)^{\lceil l/2\rceil}\|g\|^2
       \le 4\epsilon\, 2^{-(l-2)_+}\|g\|^2 .                        \tag{4}
$$
Use $\xi^k\le1/16$ and separate $l=1$. On the other exteriors, **each** conditional column encounters at least $l/2$ good bonds between the two times. Their locations may differ between columns. Chain composition and conditional tensorization as in IC106 give maximal correlation at most $\rho^l$, $\rho=\sqrt{2/5}$. Bound its covariance by this factor times the arithmetic mean of the two conditional variances. On exceptional exteriors simply drop the nonnegative product of the two conditional means for an **upper** bound. This yields
$$
 C_u(g)\le \rho^l V(g)+4\epsilon\,2^{-(l-2)_+}\|g\|^2
 \quad(l\ge1),\qquad C_u(g)\le V(g)\quad(l=0).
$$
An absolute covariance on the exceptional part would not follow from that argument. Nor could (3) be replaced by an unweighted probability.

For $A_M f=M^{-1}\sum_{t=0}^{M-1} f_t$ the conditional variance averaged over the exterior equals
$M^{-2}[M V(f)+2\sum_{u=1}^{M-1}(M-u) C_u(f)]$ by stationarity. For $g\ge0$, sum the last bounds, with $kb$ possible lags per $l$. For general $f=f_+-f_-$ apply them to the two **nonnegative** functions separately and use the squared triangle bound on the two centered averages. The squared norms add and $d(f_+)+d(f_-)\le d(f)$ by the pointwise increment inequality. Hence for every integer $M\ge1$,
$$
 E\operatorname{Var}(A_M f\mid\mathcal F)
       \le \frac{C T}{M}\left(Td(f)+\epsilon\|f\|^2\right).          \tag{5}
$$
The same reasoning with a fixed row support $S$ permits $|D\cap S|$ in place of $3n^3$ for that move, since the remaining conditional columns integrate out. No such locality of a transferred row reading is assumed.

## 3. Keep the path through all changes of color

By Jensen and $1-x^t\le t(1-x)$ on $[0,1]$,
$\|A_M f-f_0\|^2\le (M-1)d(f)$. Use the **same function** $A_M f$ at every move. The difference of its last and first values is the sum of its new residuals minus the sum of its old residuals, each centered on the retained record of its own move. The new residuals are forward martingale differences and the old ones are backward martingale differences, since each move draws independently from the posterior under stationarity. By [PS105 (1)](period105.md) the mean square is at most four times the sum of the expected conditional variances. Temporal redraws have zero cost. Inserting (5) and using the triangle inequality at the two ends gives
$$
 \sqrt{2D_s(f)}
   \le 2\sqrt{(M-1)d(f)}+
    2\sqrt{CsT(Td(f)+\epsilon\|f\|^2)/M}.
$$
Take $M=\lceil T\sqrt s\rceil$ to prove (1). This argument covers all fresh second-color staple fields, even after an overlapping first move. It does not cover restarting an independent exterior history given just the current row after each move. That operation changes $A_M f$.

For the private successes of [PS105 §3](period105.md), $N=j-2L$, let $h=P^{\lceil N/2\rceil}E[I\mid X_L]$. On the fresh conditional path through $X_L$, use PS105 (4) and (1) here. With $p=EI>0$, $p\phi=E[I(1-I')]$, the last unsmoothed success $I_s$ drawn as in PS105 (6) satisfies
$$
 \Pr(I_s=0\mid I=1)
 \le \tfrac12\left(2\sqrt\phi+
     \sqrt{2 C\sqrt s\,(T\phi/N+\epsilon)}\right)^2 .               \tag{6}
$$
Indeed $\|I-h\|_2,\|I_s-h_{\rm last}\|_2\le\sqrt{p\phi}$ at their respective ends, $d(h)\le p\phi/N$ and $\|h\|^2\le p$. Use the triangle inequality and equal success masses. Thus a collapsing cut with $N\asymp j$ survives even $O((j/T)^2)$ moves in this endpoint test when $\epsilon\le j^{-2}$. This does not assert simultaneous survival of the raw indicator at all intermediate times. A positive lower bound at the longer budget would need a new argument.
