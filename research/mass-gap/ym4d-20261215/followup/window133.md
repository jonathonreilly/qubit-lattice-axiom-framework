# MW133. A Wilson regime where every delayed comparison fails

21 December 2026 UTC. Working consequence of the stated magnetic and pressure inputs. Pure isotropic Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_f/2)$ and the ordinary periodic cube of [DL133 §1](delay133.md). Use its full gauge-invariant transfer with both spatial half weights, time integrations and actual Perron divisor. These are analytic Wilson estimates on prior working arguments. No free gas approximation, simulation, empirical inference or independent certification.

## 1. All six failures

Suppose $m,\beta\to\infty$, $\log(1+\beta)=O(\log m)$ and
$$
 m\le C L,\qquad L=\beta^{17/36}/\log^a(2\sqrt\beta)
$$
for the sufficiently large fixed exponent of [RE71 (1)–(2)](rate71.md). This is a comparison range. It is **not** assumed to be the calibration of [MP112](match112.md). Use $n_0$ near $m$, $n_{j+1}=2n_j+D$ for a fixed number $k\ge1$ of steps, $D$ near $A m\log m$ with $A>0$ fixed, both rounded up to multiples of four. Let $M=n_k$, $N=2M$, $V=N^3$ and $x_j=G(n_j)/V$ as there. On RE71's full heat-drop inputs and [OS40 (2)](oneside40.md), for every $0\le j\le k$,
$$
 m^{-3-o(1)}\le x_j\le
 m^{-s_m+o(1)},\qquad
 s_m=\min\!\left(3,\frac{9\log\beta}{8\log m}\right)
     \ge 81/34-o(1).                                               \tag{1}
$$
In particular at **each** $j<k$,
$$
 m^{30/17-o(1)}\le \frac{x_{j+1}}{x_j^2}\le m^{6-s_m+o(1)}.        \tag{2}
$$
If $\beta\ge m^{8/3-o(1)}$ each quotient is $m^{3+o(1)}$. The same statements hold for the averages $U_{n_j}$ in [WS133 (1)](score133.md) on its inputs, with the same exponents. In DL133 (2) even the sum of the two proposed upper terms divided by the left side tends to zero at every step. This is an obstruction on the actual model, including the last step. It does not assert that an interacting physical match exists at those couplings.

**Proof.** OS40 with period $n_j\ge m$, side $N$, gives
$x_j\le C \log^P(2\sqrt\beta)\min(m,\beta^{3/8})^{-3}$ for a fixed $P$. The assumed relation to $L$ forces $\log\beta/\log m\ge36/17-o(1)$. For the lower bound sum the even drops $G(l)-G(l+2)$ at the same spatial side, $n_j\le l< n_j+m$. Fix any $\eta>0$. For large $m$ we have $l\le C_0 m\log m$, $l\le N$ and $l/L\le C_1\log m$ with constants independent of $j$. Choose a fixed $\epsilon>0$ with $C_1\epsilon<\eta$. There are two cases for each term.

* For $l\ge C_\epsilon L$ also $N\ge C_\epsilon L$. By the full log-heat statement of RE71 (2), the drop divided by $V$ is at least $c_\epsilon L^{-4}e^{-\epsilon l/L}\ge c'_\epsilon(m\log m)^{-4}m^{-\eta}$.
* For $l<C_\epsilon L$, $r=\min(N,l,L)\ge l/\max(1,C_\epsilon)$. RE71 (1) gives $c'_\epsilon (m\log m)^{-4}$ after division by $V$.

The factor three between links and spatial sites is included in the constants. There are at least $c m$ terms. The remaining log trace is nonnegative. Take $m$ large at fixed $\eta$, then let $\eta$ decrease. This proves (1). Dividing gives the sharper lower $m^{2s_m-3-o(1)}$, hence (2). The additive $m^{-4}$ is too small by (1). For example $\beta=m^{14/5}$ also puts every $n_j$ in [AW75 (3)](window75.md), where [AP75 (1)](alternate75.md) gives a second lower of order $n_j^{-3}$ by using the whole alternating loss. These comparisons are consistent with the separate magnetic limit of [GX71](gibbs71.md).

**Failure at a moving scale.** If an asserted family of comparisons holds eventually for some fixed $A,K$ along a refinement, it is necessary there that $m/L\to\infty$. Otherwise take a subsequence with $m/L$ bounded. This sharpens the diagnosis of failure for the particular finite tests. The exclusion of the magnetic scaling itself was already in RE71 and GX71. The lower bound on $m/L$ is not sufficient. The finite comparisons could also fail because of states lost in the matched limit.

## 2. A shorter test outside the excluded range

For any sequence with $\beta\ge m^{3/2}$ and $\log(1+\beta)=O(\log m)$, the OS40 upper *alone* pays for entry with $s=27/16-o(1)$. Set $k=1$ and use just
$$
 M=2n_0+D,\qquad N=2M,\qquad
 x_1\le K m^{1/32}x_0^2+K m^{-4}.                                  \tag{3}
$$
The required step, if true, gives $x_1\le m^{-3-11/32+o(1)}$. Thus the DL133 proof with [HD54](hard54.md) gives every physical lower rate strictly below $11/(32A)$ on all larger cubes and, on the indicated additional inputs, the selected phase. The same is true with $U$ in (3). Reducing the number of tests changes $M$ and the spatial cube. It is not permission to stop early on the six-step cube. In general, if $\beta\ge m^b$ for fixed $b>0$, substitute $\max(1/11,\min(3,9b/8))$ for the entry exponent in DL133 §2 and allow the OS40 log powers. This gives the admissible number of steps before testing, without fitting a delay to observed heat values.

For a separate adverse test, a uniform norm gap by itself does not imply (3) or DL133 (2). On a finite state space of size $1+\lceil e^{N^2}\rceil$ let $P=\Pi+e^{-g/m}(1-\Pi)$ with $\Pi$ projection onto constants for uniform probability and fixed $g>0$. This symmetric positive Markov transfer has exactly that physical gap but $G(n_j)=N^2-O(\log m)$ up to a vanishing error, so its density is of order $1/N$. It passes the $1/11$ entry and fails all six comparisons. It has no Wilson locality or OS40 premise. This is why failure on a new sequence needs diagnosis using the same local and volume inputs.

**Decision.** Seek the location of the selected coupling relative to $L$. On or below a bounded multiple of $L$, attempting these delayed upper bounds is contradicted by (1)–(2). For $m/L\to\infty$ attack the latest comparison with the number of steps justified by the actual entry bound. Test the response of the two separately normalized exteriors, including rare prefixes, before taking an absolute value. Retain the [RF133](refinement133.md) spatial-first route against the excess-degeneracy failure. [Checks](window133.py) test exponents, scale choices and the adverse transfer.
