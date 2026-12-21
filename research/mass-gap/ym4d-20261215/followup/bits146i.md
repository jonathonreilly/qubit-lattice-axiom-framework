# BI146i. A cubic heat lower out to logarithmic physical times on one selected run

21 December 2026 UTC. Working argument on the stated November source inputs, subject to independent review. Use [AR146i §1](arc146i.md)'s normalization for Wilson SU(2) and [PN144 §1](wp144a.md)'s order and freedom of selection. Write $G_B=\log Z(B)$ and $G_B^0$ for the log trace restricted to the eight flat-flip invariants. The Perron divisor is always that of the actual ordinary transfer on the given spatial cube.

## 1. Result

For every prescribed $\epsilon>0$ one can choose **one** November run and $c>0$ such that on all sufficiently late prescribed periods $L$, uniformly at its meshes $m=m_N$, $s=mL$, simultaneously for integer $2\le B\le s/4$,
$$
       G_B\ \ge\ c L^3 e^{-\epsilon B/m},\qquad
       G_B^0\ \ge\ c L^3 e^{-\epsilon B/m}-\log 8 .                 \tag{1}
$$
This is **absolute** heat. In particular for every proposed finite $C_*>0$ and $\delta<3$, there is a single choice on which even $G_B^0\le L^{\delta+o(1)}$ fails throughout $2\le B\le C_*m\log L$. Take $\epsilon C_*<3-\delta$. This excludes a run-independent $C$ in the polynomial trace test [MP142 (1)](match142.md), with any finite degree. It goes beyond a finite physical window and keeps the mesh-first order. It does not exclude a $C$ chosen after the run or give this conclusion for the balanced comparison [AR146i (1)](arc146i.md).

The proof keeps a positive-energy **difference** in the measured correlations, so a static signal would not suffice. The comparison of their information with the trace can still charge static entropy. No identification of the auxiliary measurements with continuum fields is assumed.

## 2. Preventing prediction at the matched scale

Use the site geometry, exact pushes, radius bound and normalized law of [PN144 §§1–3](wp144a.md). As there, after fixing the stage-zero data, request a sufficiently large **fixed** reference bar $b$. Use its actual issued history for every mesh and period and the actual coupling throughout. All small errors below concern the selection of this bar at fixed auxiliary constants, uniformly in the histories and $L\ge\lceil\log^5 b\rceil^2$. There will be no limit of the bar after fixing the run.

Let $c_0>4(J_0+7)+4$ be integral. Use a slab of width $w=2c_0m$ and all $n=L^3$ coarse spatial centers in it. Let $F_i$ be the fine conditional mean of the spatial face reading $X_i$ in [MS143i §1](signal143i.md), with the level-zero law just specified. Write $f_i=F_i-\mu$ for the one-face Gaussian mean $\mu$ there. The $f_i$ are real, time even and bounded by one in modulus. No spatial independence is imposed, even on overlapping neighborhoods. With $\mathbb E$ on the actual periodic cube at length $s$, for every fixed integer $j>2c_0$,
$$
 \mathbb E f_i(0) f_i(jm)=
             \lambda_* j^{-8}+O(j^{-9})+o_j(1),\qquad
 \lambda_*=\frac{6}{\pi^4(1+2u_0)^5}\ge\lambda_{\min}>0 .          \tag{2}
$$
Use [GL143i (1)](gaussian143i.md) on the output, disjoint randomness at the **two times** and MS143i (1)–(2) on its symbol. The constant of the large-$j$ error and $\lambda_{\min}$ depend only on the fixed stage data. The same symbol works at all lags on a given cube. We will use (2) at only six fixed arguments, including repetitions.

For independent fine cubes numbered 1 and 2,
$$
 \frac1n\log\mathbb E_{1,2}
       \exp\left(h\sum_i f_i^{(1)}(0) f_i^{(2)}(0)\right)
                      \le C h^2+o(1)                               \tag{3}
$$
at each fixed $0<h\le1$. Here is the needed single-slab form. Put $p=2\lfloor s/(2w)\rfloor$, $g=s-pw$. Apply [AR146i (4)](arc146i.md) at $t=e=s$ to the self-adjoint marked transfer on two copies with the displayed insertion on a width-$w$ slab. Its argument only needs $t-w=g/p+(1-1/p)e$. After normalizing, the log moment is bounded above by $1/p$ times the log moment of $p$ successive insertions on the **same two original cubes**, with the leftover gap $g$. All centers align on the matched grid. Apply conditional Jensen given both fine arrays. The sum in the exponent is the conditional mean of the sum with factors $X_i^{(a)}-\mu$, by independence between the two blocking experiments. The masked two-copy bound [HV144 (5)](heat144.md) gives $L^4[Ch^2+o(1)]$ before dividing by $p$. Its rectangular-tile version uses PN144 §3, pairing identical tiles of the two copies. The bad-tile price, trace-norm comparison in sum of absolute errors, and bounded overlap of the retained functions are unchanged up to uniform constants for the sixteen shapes. Since $pn\asymp L^4$, this proves (3).

Draw signs $X'_i\in\{-1,1\}$ with conditional means $\tau f_i$, independently given the fine slab, $0<\tau<1$ fixed. Denote their joint distribution by $P$ and uniform independent signs by $U$. For the prediction $p_i=\mathbb E(X'_i\mid X'_{<i})$ in any one fixed ordering,
$$
 \frac1{2n}\sum_i \mathbb E p_i^2
  \le \frac{D(P\Vert U)}n
  \le \frac1n\log\sum_x P(x)^2/U(x)
  = \frac1n\log\mathbb E_{1,2}\prod_i(1+\tau^2 f_i^{(1)} f_i^{(2)})
  \le C\tau^4+o(1).                                                \tag{4}
$$
These are the entropy chain rule with binary Pinsker, Jensen, summation of a single sign in each factor, then $1+x\le e^x$ and (3). A small noise amplitude makes the prediction cost fourth order while retaining a second-order correlation. This avoids requiring a surface estimate on an arbitrary microscopic exterior at fixed physical spacing.

## 3. Propagate only a nonstatic signal

At any translated slab use the same sign channel, fresh randomness and **the same prediction functions**. Set $A_i=X'_i-p_i$, so $|A_i|\le2$. At a center separation $d>w$ with $s-d>w$, write
$$
              C(d)=n^{-1}\sum_i\mathbb E A_i(0) A_i(d).
$$
After integrating out the signs on each slab separately the effective mark is $\tau f_i-\mathbb E(p_i\mid\text{fine slab})$. For $V=n^{-1}\sum_i\mathbb E p_i^2$, Cauchy gives
$$
 \left|C(d)-\frac{\tau^2}{n}\sum_i\mathbb E f_i(0) f_i(d)\right|
                   \le 2\tau\sqrt V+V .                            \tag{5}
$$
Using the raw sign norm instead of the conditional mean in the cross terms would lose a power of $\tau$.

Choose a fixed even $k>4c_0+4$, as large as needed below. For $D=km$ define
$$
              H(d)=C(d)-2C(d+D)+C(d+2D).
$$
At $d=D,D/2$ use (2), first taking $k$ large in the large-$j$ error, then $\tau$ small in (4)–(5), then requesting the bar sufficiently large for these fixed choices. For example require absolute error at most $.01\,\tau^2\lambda_{\min} k^{-8}$ per $C$ against its leading term. This is possible since $2\tau\sqrt{2C\tau^4}+2C\tau^4=O(\tau^3)$ and the other errors vanish in the indicated order. The second difference of $x^{-8}$ with increment one is greater than $.99$ at one and less than $256$ at one half. Hence
$$
 H(D)\ge .9\,\tau^2\lambda_* k^{-8},\qquad
 H(D/2)\le 257\,\tau^2\lambda_* k^{-8}.                             \tag{6}
$$

Each sign-averaged residual is a bounded time-even slab mark, including the predictions about all earlier sites. Its marked kernel $M_i$ is self-adjoint. Thus $C(d)$ is a sum with weights
$$
 \frac{|(M_i)_{ab}|^2}{nZ(s)} r_a^{s-d-w}r_b^{d-w}
$$
on positive transfer eigenvalues, summed over $i,a,b$. Terms with either eigenvalue zero vanish because the gaps are positive. For $H(d)$ multiply each weight by $(1-(r_b/r_a)^D)^2$. The diagonal in energy vanishes exactly. Use only terms $r_b<r_a$ and denote this sum by $H_+(d)$. If $d+D\le s/2$, swapping $a,b$ shows that a deleted increasing term is at most its decreasing partner, since their ratio is $(r_b/r_a)^{s-2d-2D}$ with $r_b<r_a$ in the retained partner. Consequently
$$
     C(d)\ge H_+(d),\qquad H_+(D)\ge H(D)/2,\qquad
     H_+(D)/H_+(D/2)\ge 2^{-10}.                                  \tag{7}
$$
The last two statements use sufficiently late periods. This is a sum of positive decaying powers, so log convexity from $D/2,D$ gives for $d=D+B$, $2\le B\le s/4$,
$$
         C(d)\ge .45\,\tau^2\lambda_{\min} k^{-8}
                     \exp[-20(\log 2) B/(km)].                     \tag{8}
$$
No relative Gaussian approximation at large $B/m$ is used.

## 4. Charge the closing arc too

Let $X'$ and $Y'$ be the two full sign lists. As in [LT143i §3](late143i.md), the correlation of each residual with its opposite is the expectation of that opposite residual times the change of prediction on adding $Y'$ to its prefix. Conditional Pinsker, $|A_i|\le2$ and Cauchy over $i$ give
$$
               n C(d)^2\le 8 I(X';Y').                            \tag{9}
$$
The periodic slab law bounds the information from above by $4G_B$. For clarity, take the two gaps $u=d-w$ and $u'=s-d-w$. Both and both complementary lengths are at least $B$ for $L$ sufficiently large. Compare the joint law to independent stationary slabs with Perron row law $\pi$. Each slab's divergence from stationary is at least the divergence of its endpoint marginal $q\,d\pi$. With $p_j$ the stationary transition density relative to $\pi$, the joint density relative to those stationary slabs is $p_u p_{u'}/Z(s)$ and $q(x)=p_s(x,x)/Z(s)$. At either gap $j$, the facing distribution is $p_j(x,y)p_{s-j}(x,y)/Z(s)$ against $\pi^2$. Thus
$$
 \mathbb E\log p_j-D(q\,d\pi\Vert\pi)
           \le G_{2j}-G_s+G_{s-j}.
$$
Indeed divide $p_j$ by the geometric mean of the diagonals $p_{s-j}(x,x),p_{s-j}(y,y)$ inside the log. Jensen, positive-kernel Cauchy for $p_{s-j}$ and $\int p_j^2=Z(2j)$ give the first two terms. Jensen on $\int q\log(p_{s-j}(x,x)/q)\,d\pi$ gives the last. This part of [PN144 (B)](wp144a.md) works also for $j>s/2$. Subtract both marginal divergences and $G_s$, then use monotonicity of $G$ and data processing. This proves the claimed upper.

Combine (8)–(9) and take $40\log 2/k\le\epsilon$ in the original choice. Positivity of the eight twisted Wilson integrals gives $G_B^0\ge G_B-\log 8$. This proves (1) with all delays tested on the same family. The choice of bar depends on the desired rate through $k$ and $\tau$. It may be very large.

[Finite checks](bits146i.py) compare independent path enumeration with the residual kernels and entropy identities. The external construction and the estimates on its blocked law remain unverified. The result leaves the physical gap and vacuum questions open.
