# AR276. Resampling a Wilson circle with one row held fixed

29 December 2026 UTC. Finite Wilson estimate and conditional physical-scale test. Uses [DC271 §2](critic271.md), [DR275 §2](display275.md) and [MD275 §2](motion275.md). [Finite checks](anchor276.py). Same-family work. No phase, empirical or arithmetic premise.

## 1. A whole block for the cost of a short temporal interval

Use ordinary four-dimensional isotropic pure SU(2) Wilson theory with probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, integrated temporal links and both spatial half actions. Write $R=T/\|T\|$, $G_j=\log\operatorname{Tr}R^j$, $d=j/2$, $8\mid j$. A sheet of law $\mu$ is this $j$-circle with a full display $z=\sqrt\beta(X+U)+N$ at one crossing, the adjacent spatial rows in one temporal frame and fresh standard Gaussian noise. Write $p$ for its display marginal. On two independent sheets as reference put the initial **density** $h(z,w)^2$ of two opposite displays of **one** ordinary circle relative to $p\otimes p$. Given the starting displays the other variables on the two sheets must be drawn independently under their respective conditional laws. Continuing to use one common path changes the experiment.

On $L^2(\mu)$ write $D$ for the integral operator of kernel $h(z,w)$, the nonnegative square root. It is the isometric lift from display space, positive semidefinite with $\|D\|_{\rm HS}=1$, $\|D\|_{\rm op}=e^{-G_j/2}$ by MD275 §1. Thus $\int h\le e^{-G_j/2}$. Integrals use product reference law.

Let $0\le r\le d-2$ be integral. Freeze a spatial row $Y$ at distance at most $r$ steps outward from either endpoint of the marked edge. Let $B$ be a fixed convex mixture of positive semidefinite self-adjoint stationary Markov operators on a sheet, each preserving one such row, possibly different ones. Examples are exact conditional resampling of the whole remaining sheet, or any sequence of Gibbs projections avoiding that row followed in reverse order. The latter can have arbitrary length. The noise may be updated in its independent coordinates. Put $b=2r+1$. Then
$$
 \boxed{\quad
 \operatorname{Tr}(B D^2)\ge e^{-(G_{j-b}-G_j)},\qquad
 \langle h,(B^k\otimes B^k)h\rangle
        \ge e^{-2k(G_{j-b}-G_j)}\quad(k=0,1,\ldots).
 \quad}                                                        \tag{1}
$$
No small-decrement assumption enters. Replacing both sheets unconditionally instead has overlap $(\int h)^2\le e^{-G_j}$, which can be tiny even if $G_{j-b}-G_j$ is small.

**Proof.** Use the DR275 half kernel $K$ relative to standard Gaussian probability $\gamma$, with $K K^*=R_0$ prior to gauge averaging and $P$ the gauge projection. Thus $R=P R_0=R_0 P$, $\|R_0\|=1$ by [TE274 §1](end274.md), and $Q=K^* P K$. For a row at exactly $r$ put
$$
 C=R^r K,\quad f(x)^2=R^{j-b}(x,x),\quad
 g_x=\frac{(R^{d-r-1}K)(x,\cdot)}{f(x)},\quad
 H_z=\frac{Q^d(z,\cdot)}{\|Q^d(z,\cdot)\|_2}.
$$
Here $R^0=I$. Both $g_x,H_z$ are unit vectors in $L^2(\gamma)$ by composition since $d-r-1\ge1$. Also $H_z=h(z,\cdot)\sqrt{dp/d\gamma}$ and $g_x$ is invariant in the row gauge. Preserving the raw spatial row suffices on either side even when the temporal frame changes.

Define the auxiliary distribution and its overlap by
$$
 \pi_z(dx)=\frac{f(x) C(x,z)\,dx}{(C^* f)(z)},\qquad
 \int g_x\,d\pi_z(x)=\sqrt{\alpha_z}\,H_z,\qquad
 \sqrt{\alpha_z}=\frac{\|Q^d(z,\cdot)\|_2}{(C^*f)(z)} .
$$
The identity uses $C^*R^{d-r-1}K=Q^d$. In the temporal frame the actual row density given $z$ is proportional to $C(x,z)(R^{j-r-1}K)(x,z)$ by cutting the arcs. Equivalently its law is $\pi_z(dx)\langle g_x,H_z\rangle/\sqrt{\alpha_z}$. Indeed contracting the numerator of $g_x$ with $Q^d(z,\cdot)$ gives $(R^{j-r-1}K)(x,z)$. Use reflection for the other orientation. Hence
$$
 E_\mu[\langle g_Y,H_z\rangle\mid z]\ge\sqrt{\alpha_z},\qquad
 E_p\frac1{\alpha_z}=\frac{\|C^*f\|^2}{e^{G_j}}
                 \le e^{G_{j-b}-G_j}.                              \tag{2}
$$
The first bound squares the overlap before averaging under $\pi_z$. The second uses $dp=e^{-G_j}\|Q^d(z,\cdot)\|_2^2 d\gamma$ and $\|C\|\le1$.

The function $g_Y(w)/\sqrt{dp/d\gamma(w)}$ has norm one on the pair and depends on the first sheet only through $Y$. Its inner product with $h$ is at least $E_p\sqrt{\alpha_z}\ge e^{-(G_{j-b}-G_j)/2}$ by (2) and Jensen. Projecting onto $Y$ on the first sheet thus gives squared norm at least $e^{-(G_{j-b}-G_j)}$. A positive semidefinite self-adjoint transition fixing $Y$ dominates this projection as a quadratic form by splitting off functions of $Y$. Average and use monotonicity of $G$ for shorter distances. This proves the first bound of (1).

The spectral distribution of $B$ against $D^2$ is a probability on $[0,1]$. Jensen gives $\operatorname{Tr}(B^k D^2)\ge\operatorname{Tr}(B D^2)^k$. Hilbert–Schmidt Cauchy against $D$ gives
$$
 \operatorname{Tr}(B^k D^2)^2
 \le \|D^{1/2}B^kD^{1/2}\|_{\rm HS}^2
 =\operatorname{Tr}(D B^k D B^k)=\langle h,(B^k\otimes B^k)h\rangle .
$$
Here $D^{1/2}$ belongs to Schatten class four. This uses positivity of the operator $D$, beyond pointwise positivity of its kernel. It does not justify replacing $B^k$ by a product of changing schedules.

## 2. One random row distance and a logarithmic tail

Use one cube $s=2M$, $8\mid M$ and one coupling for every $8\mid j$ in $[M/2,M]$. Take $\tau=10^{-8}M$. Draw a common $t\in(0,\tau]$ with cumulative probability
$$
 F(u)=H((1+\log(\tau/u))^{-1/2})/H(1),\qquad
 H(v)=4v-3v^2+\tfrac43v^3-\tfrac14v^4 .
$$
Then $F(u)\ge(1+\log(\tau/u))^{-1/2}$ by concavity on $[0,1]$. This uses the fourth-power profile of [M40988](sources275.md) with a different argument. Let $b(t)$ be the largest positive odd integer at most $t$, or zero if there is none. If zero, leave both sheets alone. Otherwise use $B_t$ as in (1) with $r=(b(t)-1)/2$, for instance the equally weighted conditional projections at the two extreme positions. Apply **one** such block independently on each sheet given $t$, forget $t$ and keep the final displays only. Take choices depending only on $b(t)$. Denote their density relative to $p\otimes p$ by $k$, law by $\mathbb P$ and affinity by $A=\int\sqrt k\,d(p\otimes p)$.

A sufficient test at a period is
$$
 A\ge19/20,\qquad
 \mathbb P\{\log k>u\}\le1/\log u
 \quad\text{for }u=2^{i-1},\ i\ge12,\ u\le G_2/2 .                  \tag{3}
$$
The raw upper $12\beta s^3$ for $G_2/2$ suffices as in [LT275 §1](tail275.md). If at least $M/32$ periods pass, then
$$
                         G_M<21/200<\log(10/9).                   \tag{4}
$$
The weak tail is paid for by slowly decaying mass at short displacements, including the rounding probability $F(1)$ at zero for $\tau\ge1$. The experiment differs from LT275.

**Proof.** For any $0<u\le\tau$ put $b=b(u)$ and $\Delta=G_{j-b}-G_j$. On the two sheets average $(B_t\otimes B_t)h$ conditional on $t\le u$, project back onto the displays, and multiply by $\sqrt{F(u)}$ to get $a$. Use $B_t=I$ for $b(t)=0$. Positivity, Jensen, stationarity and (1) give
$$
 a^2\le k,\quad \int a\le e^{-G_j/2},\quad
 w=\int a^2\ge\langle a,h\rangle^2\ge F(u)e^{-4\Delta}.              \tag{5}
$$
The shared event costs $F(u)$ once. Independent distances would cost its square here.

Write $G=G_j$. First take $u=\tau$. Since $A\le\int a+\sqrt{1-w}$, each success with $G\ge L=21/200$ forces $\Delta\ge(19/20-e^{-G/2})^2/4$. In $[L,1/5)$, $[1/5,2)$ and $[2,4096)$ use respective lower bounds $2\cdot10^{-7},4\cdot10^{-4},.08$.

For $y=2^i\ge4096$ and $y\le G<2y$, take $u=\tau/y^2$. On $\log k\le y/2$ use $a^2\le e^{y/4}a$. By (3) at $y/2$,
$$
 \frac{e^{-4\Delta}}{\sqrt{1+2\log y}}\le w
       \le e^{-y/4}+1/\log(y/2),\qquad \Delta\ge 1/10 .
$$
Indeed multiplying the upper by $\sqrt{1+2\log y}$ gives less than $.6$ at $4096$ and both terms decrease thereafter, whereas $e^{-.4}>.6$.

In each range of width $W$ the assigned $b$ is fixed. If $b=0$ the required positive increment is impossible. Otherwise partition the successes by residue modulo $b$. In each class the intervals $(j-b,j]$ are disjoint. After omitting the first, their decrements sum to at most $W$ by monotonicity. Thus at most $b(1+W/\delta)$ successes occur if $\Delta\ge\delta$. Assuming $G_M\ge L$, the total divided by $M$ is at most
$$
 10^{-8}\left(3+\frac{.095}{2\cdot10^{-7}}+
 \frac{1.8}{.0004}+\frac{4094}{.08}
 +\sum_{i\ge12}(2^{-2i}+10\cdot2^{-i})\right)<1/32 .
$$
This proves (4). The tail is tested only at dyadic thresholds above a large intercept. Neither a bounded mean log likelihood nor diffusion control is used.

## 3. Price, discrimination and scope

For a direct scalar test use [LT275 §2](tail275.md)'s six real lowest nonzero modes at $\mu=1/(m\log m)$ on the same finite circles. For one standardized displayed coordinate $f=z/\sqrt v$ and an allowed anchor $Y$,
$$
 E\operatorname{Var}(f\mid Y)\le(4r+3)/v.
$$
Compare with $2Y/\sqrt v$ on this mode. A difference along $l$ temporal edges has variance at most $l$ since the Gaussian action gives $D_t(D_t^*D_t+\omega_0^2 I)^{-1}D_t^*\le I$ for the time difference matrix and positive squared spatial frequency including mass. Use paths of lengths $r,r+1$ and add one unit noise. The product $f_i f_l$ costs at most four times this bound by Gaussian regression and independence of modes, including $2(1-\rho^4)$ for the square at correlation $\rho$ to its row value. Therefore the one-display compressed transition given the clock moves these functions in $L^2$ by at most $\sqrt{6\cdot10^{-8}}$ and twice that respectively, since $(1-x)^2\le1-x$ on $[0,1]$, $v\ge M/2$ eventually and $4r+3\le3b$. Projection and convex averaging preserve these bounds. In LT275 (4) the mean and second moment errors are at most $.003$ and $.062$ by the same Cauchy estimates. At $r_{\rm corr}\ge3/8$ this still forces $1-A>1/20$ at every period. The massive $\mu=\lambda/m$, $\lambda>0$, passes at sufficiently large fixed aspect by the original information upper there and data processing conditional on the independent clock. No Gaussian identification of SU(2) is assumed.

An extra reversible bit of ratio $e^{-1/m^2}$ contributes $\log2+o(1)$ to $G_M$ for all positive stationary weights, even those vanishing in the limit. Keeping its full half-step and row variables in this product experiment precludes enough successes by (1)–(4). Dropping that factor spoils the kernel norm premise. In independent replications log heats and costs in (1) add and affinities multiply. Draw all clocks afresh across experiments. Given exact independent outer draws and density evaluation, the estimator $k^{-1/2}$ under $\mathbb P$ has second moment at most one, and each tail uses a bounded indicator. Chebyshev costs $\lceil1/(\epsilon^2\zeta)\rceil$ trials for one estimate within $\epsilon$ at failure probability $\zeta$. The likelihood and conditional draws remain real costs, not supplied by (1).

**Decision.** Test the extreme-row conditional projections in (3) at the [UV235](outside235.md) tuning, $M/m\to A_0\in(0,\infty)$, before approximating them by short local sweeps. This removes the need to control the posterior diffusion coefficient, while retaining exact conditional Wilson laws. A lower witness as in the six-mode test would defeat the proposed affinity even after all other links are resampled. Neither upper in (3) on dependence has been obtained for Wilson. Given (4), [OR263 (1)](orbit263.md) would give $\|R_l^h v\|\le e^{-ch/M}\|v\|$ on every cube $l\ge2M$, every integer $h\ge0$ and the entire Perron complement, including a normalized survivor after any wait. With $h=\lfloor mT_0\rfloor$ this yields $e^{-cT_0/A_0}$ after volume first at each cutoff then mesh on a common total translated Gram match including the constant. The interacting construction, unselected vacuum and physical edge remain open. No general-group conclusion.
